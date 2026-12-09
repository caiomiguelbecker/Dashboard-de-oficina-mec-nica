# ========================================
# Import bibliotecas necessárias
# ========================================

import sqlite3

# ========================================
# Criação base do banco de dados em SQLite
# ========================================

DB_NAME = 'oficina.db'

class Database:
    def __init__(self, db_name=DB_NAME):
        self.conn = sqlite3.connect(db_name)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.create_tables()
        self.seed_data()
    
    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS clientes  
                                    
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    email TEXT NOT NULL UNIQUE,
                                    telefone TEXT NOT NULL
                                )
                       
                            """
        )
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS veiculo
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    cliente_id INTEGER NOT NULL,
                                    modelo TEXT NOT NULL,
                                    placa TEXT NOT NULL UNIQUE,
                                    ano INTEGER NOT NULL,
                                    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
                                )
                            """
        )
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS servicos
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    carro TEXT NOT NULL,
                                    descricao TEXT,
                                    preco REAL NOT NULL,
                                    id_veiculo INTEGER NOT NULL,
                                    FOREiGN KEY (id_veiculo) REFERENCES veiculo(id) ON DELETE CASCADE
                                )
                            """
        )
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS pecas
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nome TEXT NOT NULL,
                                    preco REAL NOT NULL,
                                    id_servico INTEGER NOT NULL,
                                    FOREIGN KEY (id_servico) REFERENCES servicos(id) ON DELETE CASCADE
                                )
                            """
        )
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS horarios
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    servico_id INTEGER NOT NULL,
                                    data_hora TEXT NOT NULL,
                                    FOREIGN KEY (servico_id) REFERENCES servicos(id) ON DELETE CASCADE
                                )
                            """
        )
        cursor.execute(
                            """
                            CREATE TABLE IF NOT EXISTS historico_servicos
                                (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    servico_id INTEGER NOT NULL,
                                    data_hora TEXT NOT NULL,
                                    FOREIGN KEY (servico_id) REFERENCES servicos(id) ON DELETE CASCADE
                                )
                            """
        )
        self.conn.commit()
        
        
# ============================================
# Inserção de dados iniciais no banco de dados
# ============================================

    def seed_data(self):
        clientes = [
            ("Ana Souza", "ana@gmail.com", "(51) 99911-1001"),
            ("Bruno Lima", "bruno@gmail.com", "(51) 99911-1002"),
            ("Carla Mendes", "carla@gmail.com", "(51) 99911-1003"),
            ("Daniel Rocha", "daniel@gmail.com", "(51) 99911-1004"),
            ("Eduarda Alves", "eduarda@gmail.com", "(51) 99911-1005"),
            ("Felipe Costa", "felipe@gmail.com", "(51) 99911-1006"),
            ("Gabriel Martins", "gabriel@gmail.com", "(51) 99911-1007"),
            ("Henrique Silva", "henrique@gmail.com", "(51) 99911-1008"),
            ("Isabela Freitas", "isabela@gmail.com", "(51) 99911-1009"),
            ("João Pereira", "joao@gmail.com", "(51) 99911-1010"),
        ]

        veiculos = [
            (1, "Volkswagen Gol", "ABC1D23", 2015),
            (2, "Chevrolet Onix", "DEF2G34", 2020),
            (3, "Fiat Uno", "GHI3J45", 2012),
            (4, "Ford Ka", "JKL4M56", 2018),
            (5, "Honda Civic", "MNO5P67", 2022),
            (6, "Toyota Corolla", "PQR6S78", 2019),
            (7, "Hyundai HB20", "STU7V89", 2021),
            (8, "Renault Sandero", "VWX8Y90", 2017),
            (9, "Jeep Renegade", "ZAB9C12", 2023),
            (10, "Fiat Argo", "CDE1F23", 2020),
        ]

        servicos = [
            ("Volkswagen Gol", "Troca de óleo e filtro", 180.00, 1),
            ("Chevrolet Onix", "Revisão completa", 450.00, 2),
            ("Fiat Uno", "Troca de pastilhas de freio", 280.00, 3),
            ("Ford Ka", "Alinhamento e balanceamento", 150.00, 4),
            ("Honda Civic", "Troca de correia dentada", 650.00, 5),
            ("Toyota Corolla", "Manutenção da suspensão", 520.00, 6),
            ("Hyundai HB20", "Troca de bateria", 380.00, 7),
            ("Renault Sandero", "Troca de pneus", 900.00, 8),
            ("Jeep Renegade", "Revisão dos freios", 320.00, 9),
            ("Fiat Argo", "Troca de filtro de ar", 120.00, 10),
        ]

        pecas = [
            ("Óleo de motor", 90.00, 1),
            ("Filtro de óleo", 35.00, 1),
            ("Filtro de ar", 45.00, 2),
            ("Pastilhas de freio", 120.00, 3),
            ("Kit de alinhamento", 40.00, 4),
            ("Correia dentada", 220.00, 5),
            ("Amortecedor", 280.00, 6),
            ("Bateria automotiva", 350.00, 7),
            ("Pneu aro 15", 450.00, 8),
            ("Disco de freio", 180.00, 9),
            ("Filtro de ar", 55.00, 10),
        ]

        horarios = [
            (1, "2026-12-09 08:00:00"),
            (2, "2026-12-09 09:30:00"),
            (3, "2026-12-09 13:00:00"),
            (4, "2026-12-10 08:30:00"),
            (5, "2026-12-10 10:00:00"),
            (6, "2026-12-10 14:00:00"),
            (7, "2026-12-11 08:00:00"),
            (8, "2026-12-11 09:30:00"),
            (9, "2026-12-11 13:00:00"),
            (10, "2026-12-11 15:00:00"),
        ]

        historico_servicos = [
            (1, "2026-12-01 10:00:00"),
            (2, "2026-12-02 11:30:00"),
            (3, "2026-12-03 14:00:00"),
            (4, "2026-12-04 09:00:00"),
            (5, "2026-12-05 15:30:00"),
            (6, "2026-12-06 16:00:00"),
            (7, "2026-12-07 10:00:00"),
            (8, "2026-12-07 11:30:00"),
            (9, "2026-12-08 14:00:00"),
            (10, "2026-12-08 16:00:00"),
        ]
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM clientes") 
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
                clientes
                )
            
            cursor.executemany(
                "INSERT INTO veiculo (cliente_id, modelo, placa, ano) VALUES (?, ?, ?, ?)",
                veiculos
                )
            
            cursor.executemany(
                "INSERT INTO servicos (carro, descricao, preco, id_veiculo) VALUES (?, ?, ?, ?)",
                servicos
                )
            
            cursor.executemany(
                "INSERT INTO pecas (nome, preco, id_servico) VALUES (?, ?, ?)",
                pecas
                )
            
            cursor.executemany(
                "INSERT INTO horarios (servico_id, data_hora) VALUES (?, ?)",
                horarios
                )
            
            cursor.executemany(
                "INSERT INTO historico_servicos (servico_id, data_hora) VALUES (?, ?)",
                historico_servicos
                )
            self.conn.commit()
            
            
    # ========================================
    # CRUD - clientes
    # ========================================

    def listar_clientes(self):
        return self.conn.execute("SELECT * FROM clientes").fetchall()

    def buscar_cliente(self, cliente_id):
        return self.conn.execute(
            "SELECT * FROM clientes WHERE id = ?", (cliente_id,)
        ).fetchone()

    def inserir_cliente(self, nome, email, telefone):
        with self.conn:
            self.conn.execute(
                "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
                (nome, email, telefone),
            )

    def atualizar_cliente(self, cliente_id, nome, email, telefone):
        with self.conn:
            self.conn.execute(
                "UPDATE clientes SET nome = ?, email = ?, telefone = ? WHERE id = ?",
                (nome, email, telefone, cliente_id),
            )

    def excluir_cliente(self, cliente_id):
        with self.conn:
            self.conn.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))

    # ========================================
    # CRUD - veiculos
    # ========================================

    def listar_veiculos(self):
        return self.conn.execute("SELECT * FROM veiculo").fetchall()

    def buscar_veiculo(self, veiculo_id):
        return self.conn.execute(
            "SELECT * FROM veiculo WHERE id = ?", (veiculo_id,)
        ).fetchone()

    def inserir_veiculo(self, cliente_id, modelo, placa, ano):
        with self.conn:
            self.conn.execute(
                "INSERT INTO veiculo (cliente_id, modelo, placa, ano) VALUES (?, ?, ?, ?)",
                (cliente_id, modelo, placa, ano),
            )

    def atualizar_veiculo(self, veiculo_id, cliente_id, modelo, placa, ano):
        with self.conn:
            self.conn.execute(
                "UPDATE veiculo SET cliente_id = ?, modelo = ?, placa = ?, ano = ? WHERE id = ?",
                (cliente_id, modelo, placa, ano, veiculo_id),
            )

    def excluir_veiculo(self, veiculo_id):
        with self.conn:
            self.conn.execute("DELETE FROM veiculo WHERE id = ?", (veiculo_id,))

    # ========================================
    # CRUD - servicos
    # ========================================

    def listar_servicos(self):
        return self.conn.execute("SELECT * FROM servicos").fetchall()

    def buscar_servico(self, servico_id):
        return self.conn.execute(
            "SELECT * FROM servicos WHERE id = ?", (servico_id,)
        ).fetchone()

    def inserir_servico(self, carro, descricao, preco, id_veiculo):
        with self.conn:
            self.conn.execute(
                "INSERT INTO servicos (carro, descricao, preco, id_veiculo) VALUES (?, ?, ?, ?)",
                (carro, descricao, preco, id_veiculo),
            )

    def atualizar_servico(self, servico_id, carro, descricao, preco, id_veiculo):
        with self.conn:
            self.conn.execute(
                "UPDATE servicos SET carro = ?, descricao = ?, preco = ?, id_veiculo = ? WHERE id = ?",
                (carro, descricao, preco, id_veiculo, servico_id),
            )

    def excluir_servico(self, servico_id):
        with self.conn:
            self.conn.execute("DELETE FROM servicos WHERE id = ?", (servico_id,))

    # ========================================
    # CRUD - pecas
    # ========================================

    def listar_pecas(self):
        return self.conn.execute("SELECT * FROM pecas").fetchall()

    def buscar_peca(self, peca_id):
        return self.conn.execute(
            "SELECT * FROM pecas WHERE id = ?", (peca_id,)
        ).fetchone()

    def inserir_peca(self, nome, preco, id_servico):
        with self.conn:
            self.conn.execute(
                "INSERT INTO pecas (nome, preco, id_servico) VALUES (?, ?, ?)",
                (nome, preco, id_servico),
            )

    def atualizar_peca(self, peca_id, nome, preco, id_servico):
        with self.conn:
            self.conn.execute(
                "UPDATE pecas SET nome = ?, preco = ?, id_servico = ? WHERE id = ?",
                (nome, preco, id_servico, peca_id),
            )

    def excluir_peca(self, peca_id):
        with self.conn:
            self.conn.execute("DELETE FROM pecas WHERE id = ?", (peca_id,))

    # ========================================
    # CRUD - horarios
    # ========================================

    def listar_horarios(self):
        return self.conn.execute("SELECT * FROM horarios").fetchall()

    def buscar_horario(self, horario_id):
        return self.conn.execute(
            "SELECT * FROM horarios WHERE id = ?", (horario_id,)
        ).fetchone()

    def inserir_horario(self, servico_id, data_hora):
        with self.conn:
            self.conn.execute(
                "INSERT INTO horarios (servico_id, data_hora) VALUES (?, ?)",
                (servico_id, data_hora),
            )

    def atualizar_horario(self, horario_id, servico_id, data_hora):
        with self.conn:
            self.conn.execute(
                "UPDATE horarios SET servico_id = ?, data_hora = ? WHERE id = ?",
                (servico_id, data_hora, horario_id),
            )

    def excluir_horario(self, horario_id):
        with self.conn:
            self.conn.execute("DELETE FROM horarios WHERE id = ?", (horario_id,))

    # ========================================
    # CRUD - historicos
    # ========================================

    def listar_historicos(self):
        return self.conn.execute("SELECT * FROM historico_servicos").fetchall()

    def buscar_historico(self, historico_id):
        return self.conn.execute(
            "SELECT * FROM historico_servicos WHERE id = ?", (historico_id,)
        ).fetchone()

    def inserir_historico(self, servico_id, data_hora):
        with self.conn:
            self.conn.execute(
                "INSERT INTO historico_servicos (servico_id, data_hora) VALUES (?, ?)",
                (servico_id, data_hora),
            )

    def atualizar_historico(self, historico_id, servico_id, data_hora):
        with self.conn:
            self.conn.execute(
                "UPDATE historico_servicos SET servico_id = ?, data_hora = ? WHERE id = ?",
                (servico_id, data_hora, historico_id),
            )

    def excluir_historico(self, historico_id):
        with self.conn:
            self.conn.execute("DELETE FROM historico_servicos WHERE id = ?", (historico_id,))