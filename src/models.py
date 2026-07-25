from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(10), nullable=False, unique=True)
    first_name: Mapped[str] = mapped_column(String(32), nullable=False)
    last_name: Mapped[str] = mapped_column(String(32), nullable=False)
    email: Mapped[str] = mapped_column(String(48), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(24), nullable=False)
    posts: Mapped[list["Post"]] = relationship(
        back_populates="usuario"
    )
    likes: Mapped[list["Like"]] = relationship(
        back_populates="usuario"
    )
    siguiendo: Mapped[list["Seguidos"]] = relationship(
        foreign_keys="Seguidos.follower_id",
        back_populates="follower"
    )

    seguidores: Mapped[list["Seguidos"]] = relationship(
        foreign_keys="Seguidos.followed_id",
        back_populates="followed"
    )
    comentarios: Mapped[list["Comentario"]] = relationship(
        back_populates="usuario"
    )


class Post(db.Model):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"),
        nullable=False
    )
    title: Mapped[str] = mapped_column(String(24))
    description: Mapped[str] = mapped_column(String(1024))
    content: Mapped[str] = mapped_column(nullable=False)
    usuario: Mapped["Usuario"] = relationship(
        back_populates="posts"
    )
    comentarios: Mapped[list["Comentario"]] = relationship(
        back_populates="post"
    )
    likes: Mapped[list["Like"]] = relationship(
        back_populates="post"
    )


class Seguidos(db.Model):
    __tablename__ = "seguidores"

    id: Mapped[int] = mapped_column(primary_key=True)
    follower_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"), nullable=False)
    followed_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"), nullable=False)
    follower: Mapped["Usuario"] = relationship(
        foreign_keys=[follower_id],
        back_populates="siguiendo"
    )
    followed: Mapped["Usuario"] = relationship(
        foreign_keys=[followed_id],
        back_populates="seguidores"
    )


class Comentario(db.Model):
    __tablename__ = "comentarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"), nullable=False)
    post_id: Mapped[int] = mapped_column(
        ForeignKey("posts.id"), nullable=False)
    comment: Mapped[str] = mapped_column(String(500), nullable=False)
    likes: Mapped[int] = mapped_column(default=0, nullable=False)
    usuario: Mapped["Usuario"] = relationship(
        back_populates="comentarios"
    )
    post: Mapped["Post"] = relationship(
        back_populates="comentarios"
    )


class Like(db.Model):
    __tablename__ = "likes"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"),
        nullable=False
    )
    post_id: Mapped[int] = mapped_column(
        ForeignKey("posts.id"),
        nullable=False
    )
    usuario: Mapped["Usuario"] = relationship(
        back_populates="likes"
    )
    post: Mapped["Post"] = relationship(
        back_populates="likes"
    )
