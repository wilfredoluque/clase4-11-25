# relaciones 1-N con ORM
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# configuración de sqlalchemy
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# declaración para usar el uri para sqlalchemy
db = SQLAlchemy(app)

# definición de modelos
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    posts = db.relationship("Post", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Usuario(name={self.name}, correo={self.email})"


class Post(db.Model):
    __tablename__ = "posts"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)

    # llave foránea
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    user = db.relationship("User", back_populates="posts")

    def __repr__(self):
        return f"POST: {self.title} - Autor: {self.user.name}"


def init_db():
    with app.app_context():
        db.create_all()
        print("✔ Base de datos creada satisfactoriamente")


# operaciones CRUD
def insert_data():
    with app.app_context():
        user1 = User(name="wilfreed", email="wil@gmail.com")
        user2 = User(name="wilfed", email="wili@gmail.com")
        user3 = User(name="wilfr", email="wi@gmail.com")

        post1 = Post(title="primer post de wil", content="primera publicación", user=user1)
        post2 = Post(title="segundo post de wil", content="segunda publicación", user=user1)
        post3 = Post(title="primer post de wilfre", content="entrada uno", user=user2)
        post4 = Post(title="primer entrada de wili", content="entrada 1", user=user3)

        db.session.add_all([user1, user2, user3, post1, post2, post3, post4])
        db.session.commit()
        print("✔ Usuarios y entradas insertadas")


def query_data():
    with app.app_context():
        print("\n📌 Listado de usuarios y sus publicaciones:")
        users = User.query.all()
        for user in users:
            print(user)
            for entrada in user.posts:
                print(entrada)


def update_data():
    with app.app_context():
        print("\n✏ Actualizando una publicación")
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "entrada actualizada de wil"
            db.session.commit()
            print("✔ Entrada actualizada")
        else:
            print("⚠ Post no encontrado")


def delete_data():
    with app.app_context():
        print("\n🗑 Eliminando usuario")
        user = User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("✔ Usuario eliminado")
        else:
            print("⚠ Usuario no encontrado")


if __name__ == "__main__":
    init_db()
    #insert_data()
    #update_data()
    #query_data()
    delete_data()  
