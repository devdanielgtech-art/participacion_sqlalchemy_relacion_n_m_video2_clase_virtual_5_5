# RELACION 1 - N

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuration de SQLAlchemy
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Declaración para usar SQLAlchemy
db = SQLAlchemy(app)
  
# Definicion de modelos
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    
    posts = db.relationship('Post', back_populates='user',cascade="all, delete-orphan")##cascade para eliminar las entradas relacionadas al eliminar un usuario

    def __repr__(self):
        return f"Usuario:{self.name}, Correo: {self.email}"

class Post(db.Model):
    __tablename__ = "posts"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    # Llave foranea
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))

    user = db.relationship('User', back_populates='posts')

    def __repr__(self):
        return f"POST: title:{self.title} user: {self.user.name} email: {self.user.email}"


# Funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente ")

# Operaciones CRUD
def insert_data():
    with app.app_context():
        # Crear objetos de tipo usuario
        user1 = User(name="Bruno Diaz", email="bruno@mail.com")
        user2 = User(name="Ricardo Tapia", email="ricky@mail.com")
        user3 = User(name="Zacarias Flores", email="zaca@mail.com")
        # Crear objetos para entradas
        post1 = Post(title="Primer post de Bruno",
            content="Primera publicación de Bruno",
            user=user1)
        post2 = Post(title="Segundo post de Bruno",
            content="Segunda publicación de Bruno",
            user=user1)
        post3 = Post(title="Primer post post de Ricardo",
            content="Entrada uno de Ricardo",
            user=user2)
        post4 = Post(title="Primera entrada de Zacarias",
            content="Entrada uno de Zaca",
            user=user3)
        db.session.add_all([user1,user2,user3,post1,post2,post3,post4])
        db.session.commit()
        print("Usuarios y entradas insertadas")
 
def query_data():
     with app.app_context():
        print("\nListado de usuarios y sus publicacion")
        # Obtener todos los registros
        users = User.query.all()
        for user in users:
            print(user)
            for post in user.posts:
                print(post)

def update_data():
    with app.app_context():
        # Actualizar post
        print("\n Actualizando una publicación")
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "Entrada ACTUALIZADA de Ricardo"
            db.session.commit()
            print("\nEntrada actualizada exisota")

def delete_data():
    with app.app_context():
        # Eliminar un usuario y sus publicaciones relacionadas
        print("\n Eliminando un usuario y sus publicaciones en cascada ")
        user = User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("\nUsuario eliminado exitosamente")
        else:
            print("\nUsuario no encontrado")

if __name__ == "__main__":
    # init_db()
    # insert_data()
    # query_data()
    # update_data()
    # delete_data()
    query_data()