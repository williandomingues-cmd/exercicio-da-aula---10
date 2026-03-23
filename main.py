from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

#Criar as tabelas
class Departamento(Base):
    __tablename__ = "departamentos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)

    funcionarios = relationship("Funcionario", back_populates="departamento", cascade="all, delete-orphan")

    #função para exibir os dados
    def __repr__(self):
        return f"Departamento: -id = {self.id} - Nome: {self.nome}"

class Funcionario(Base):
    __tablename__ = "funcionarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cargo = Column(String(100), nullable=False)
    salario = Column(Float, nullable=False)

    # Chave estrageira
    departamento_id = Column(Integer, ForeignKey("departamentos.id"))

    #Relacionamento
    departamento = relationship("Departamento", back_populates="funcionarios")

    #função para exibir os dados
    def __repr__(self):
        return f"Funcionario: -id = {self.id} - Nome: {self.nome} - Cargo: {self.cargo} - Salario: {self.salario}"
   

engine = create_engine("sqlite:///empresa.db")

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)


#Cadastrar os departamentos
def cadastrar_departamento():
    with Session() as session:
        try:
            departamento1 = input("Digite o nome do departamento: ").strip().lower()
            departamento2 = input("Digite o nome do 2° departamento: ").strip().lower()

            #Criar os objetos
            dep01 = Departamento(nome=departamento1)
            dep02 = Departamento(nome=departamento2)

            #Adicionar os departamentos
            session.add_all([dep01, dep02])
            session.commit()
            print(f"Departamento criado com sucesso!")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

#Chamar a função
# cadastrar_departamento()

def cadastrar_funcionario():
    with Session() as session:
        try:
            nome = input("Digite o nome do funcionario: ").capitalize()
            cargo = input(f"Digite o nome o cargo do funcionario {nome}: ").capitalize()
            salario = float(input(f"Digite o salario do funcionario {nome}: "))
            #Buscar o departamento do funcionario
            #Como buscar uma informação no banco com sqlalchemy:
            ti = session.query(Departamento).filter_by(id=1).first()

            #criar os funcionarios
            funcionario = Funcionario(nome=nome, cargo=cargo, salario=salario, departamento=ti)
            #adicionar o funcionario
            session.add(funcionario)
            session.commit()
            print(f"Funcionario cadastrado com sucesso! ")

        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

#cadastrar_funcionario()

def listar_departamentos():
    with Session() as session:
        try:
            #Buscar os departamentos > Funcionarios
            departamentos = session.query(Departamento).all()
            for depart in departamentos:
                print(f"\n{depart.nome}")
                for funcionario in depart.funcionarios:
                    print(funcionario)
                
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

#listar_departamentos()

#Deletar os funcionarios
def deletar_funcionario():
    with Session() as session:
        try:
            nome = input("Digite o nome do usuario que deseja deletar: ").capitalize().strip()
            funcionario = session.query(Funcionario).filter_by(nome=nome).first()
            if funcionario == None:
                print(f"Não encontrei um funcionario com esse nome!")
                return
            else:
                session.delete(funcionario)
                
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

deletar_funcionario()