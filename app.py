from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///tutorial.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False

db = SQLAlchemy(app)

#definicion del modelo



class User(db.Model):
    __tablename__ ="users"
    id =db.Column(db.Integer,primary_key=True)
    name= db.Column(db.String,nullable=False)
    email=db.Column(db.String, nullable=False,unique=True)

    def __repr__(self):
        return f"<user(name='{self.name}',email='{self.email}')"
    
    #funcion para inisilizar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("base de datos creada satisfactoriamente")

#iperaciones CRUD
def insert_users():
    with app.app_context():
        #instansiacion de objetos de tipo user
        user1 = User(name="Wilfredo luque mayta",email="wilfredoluquemayta@gmail.com")
        user2 = User(name="wil luque ",email="willuquemayta@gmail.com")
        user3 = User(name="Wilfre luque",email="wilfredolu@gmail.com")
        #adicion de objetos(registros en la tabla)
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)

        #consolida los cambios en la base de datos
        db.session.commit()
        print("Usuarios insertados")




#consultas a la base de datos

def query_users():
    #consultar todos los registros de una tabla
    print("listado de usuarios")
    with app.app_context():
        users=User.query.all()
        for item in users:
            print(item)


        #consultas que cumplan sierta condicion
        print("listado de registros filtrados")
        filtrados= User.query.filter(User.id >=2).all()
        for item in filtrados:
            print(item)

        #consulta de un solo usuario
        print("obtener un solo registro")
        user=User.query.filter_by(id=1).first()
        if user:
            print(user)
        else:
            print("usuario no encontrado")

        #para actualizar un registro

def update_user():
    with app.app_context():
        print("\nActualizacion de un registro")
        user =User.query.filter_by(id=1).first()
        if user:
            user.name="disipline siuu"
            user.email="disipline@gmai.com"
            #consolidar los cambios en la base de datos
            db.session.commit()
            print("usuario actualizado:", user)
        else:
            print("usuario no encontrado")

def delete_user():
    with app.app_context():
        print("\nEliminacion de un registro")
        user=User.query.filter_by(id=3).first()
        if user:
            db.session.delete(user)
            #consolida los cambios en la base de datos
            db.session.commit()
            print("usuario eliminado satisfactoriamente")
        else:
            print("Usuario eliminado")
            
            



if __name__ == "__main__":
    init_db()
    insert_users()
    query_users()
    update_user()
    delete_user()


