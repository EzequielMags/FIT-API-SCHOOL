from flask import request, jsonify
from models.aluno import Aluno
from models import db
from flasgger import swag_from

class AlunoController:

    @staticmethod
    @swag_from({
        'tags': ['Alunos'],
        'summary': 'Lista todos os alunos',
        'responses': {
            '200': {
                'description': 'Lista de alunos',
                'content': {
                    'application/json': {
                        'example': [
                            {
                                'id': 1,
                                'nome': 'Maria',
                                'idade': 16,
                                'turma_id': 2,
                                'data_nascimento': '2009-03-10',
                                'nota_primeiro_semestre': 7.5,
                                'nota_segundo_semestre': 8.0,
                                'media_final': 7.75
                            }
                        ]
                    }
                }
            }
        }
    })
    def listar_alunos():
        alunos = Aluno.query.all()
        return jsonify([
            {
                'id': a.id,
                'nome': a.nome,
                'idade': a.idade,
                'turma_id': a.turma_id,
                'data_nascimento': a.data_nascimento.isoformat() if a.data_nascimento else None,
                'nota_primeiro_semestre': a.nota_primeiro_semestre,
                'nota_segundo_semestre': a.nota_segundo_semestre,
                'media_final': a.media_final
            } for a in alunos
        ]), 200

    @staticmethod
    @swag_from({
        'tags': ['Alunos'],
        'summary': 'Cria um novo aluno',
        'requestBody': {
            'required': True,
            'content': {
                'application/json': {
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'nome': {'type': 'string'},
                            'idade': {'type': 'integer'},
                            'turma_id': {'type': 'integer'},
                            'data_nascimento': {'type': 'string', 'format': 'date'},
                            'nota_primeiro_semestre': {'type': 'number'},
                            'nota_segundo_semestre': {'type': 'number'}
                        },
                        'required': ['nome', 'idade', 'turma_id']
                    },
                    'example': {
                        'nome': 'Maria',
                        'idade': 16,
                        'turma_id': 2,
                        'data_nascimento': '2009-03-10',
                        'nota_primeiro_semestre': 7.5,
                        'nota_segundo_semestre': 8.0
                    }
                }
            }
        },
        'responses': {
            '201': {'description': 'Aluno criado com sucesso'},
            '400': {'description': 'Dados inválidos'}
        }
    })
    def criar_aluno():
        data = request.get_json(silent=True) or {}

        nome = data.get('nome')
        idade = data.get('idade')
        turma_id = data.get('turma_id')
        data_nascimento = data.get('data_nascimento')
        nota1 = data.get('nota_primeiro_semestre')
        nota2 = data.get('nota_segundo_semestre')

        if not nome or not idade or not turma_id:
            return jsonify({'error': 'nome, idade e turma_id são obrigatórios'}), 400

        try:
            from datetime import datetime
            nascimento = datetime.strptime(data_nascimento, '%Y-%m-%d').date() if data_nascimento else None
        except ValueError:
            return jsonify({'error': 'data_nascimento deve estar no formato YYYY-MM-DD'}), 400

        media = None
        if nota1 is not None and nota2 is not None:
            media = round((nota1 + nota2) / 2, 2)

        aluno = Aluno(
            nome=nome,
            idade=idade,
            turma_id=turma_id,
            data_nascimento=nascimento,
            nota_primeiro_semestre=nota1,
            nota_segundo_semestre=nota2,
            media_final=media
        )
        db.session.add(aluno)
        db.session.commit()

        return jsonify({
            'id': aluno.id,
            'nome': aluno.nome,
            'idade': aluno.idade,
            'turma_id': aluno.turma_id,
            'data_nascimento': aluno.data_nascimento.isoformat() if aluno.data_nascimento else None,
            'nota_primeiro_semestre': aluno.nota_primeiro_semestre,
            'nota_segundo_semestre': aluno.nota_segundo_semestre,
            'media_final': aluno.media_final
        }), 201

    @staticmethod
    @swag_from({
        'tags': ['Alunos'],
        'summary': 'Busca um aluno por ID',
        'parameters': [
            {
                'name': 'id',
                'in': 'path',
                'required': True,
                'schema': {'type': 'integer'}
            }
        ],
        'responses': {
            '200': {'description': 'Aluno encontrado'},
            '404': {'description': 'Aluno não encontrado'}
        }
    })
    def buscar_aluno(id):
        aluno = Aluno.query.get(id)
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        return jsonify({
            'id': aluno.id,
            'nome': aluno.nome,
            'idade': aluno.idade,
            'turma_id': aluno.turma_id,
            'data_nascimento': aluno.data_nascimento.isoformat() if aluno.data_nascimento else None,
            'nota_primeiro_semestre': aluno.nota_primeiro_semestre,
            'nota_segundo_semestre': aluno.nota_segundo_semestre,
            'media_final': aluno.media_final
        })

    @staticmethod
    @swag_from({
        'tags': ['Alunos'],
        'summary': 'Atualiza um aluno por ID',
        'parameters': [
            {
                'name': 'id',
                'in': 'path',
                'required': True,
                'schema': {'type': 'integer'}
            }
        ],
        'requestBody': {
            'required': True,
            'content': {
                'application/json': {
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'nome': {'type': 'string'},
                            'idade': {'type': 'integer'},
                            'turma_id': {'type': 'integer'},
                            'data_nascimento': {'type': 'string'},
                            'nota_primeiro_semestre': {'type': 'number'},
                            'nota_segundo_semestre': {'type': 'number'}
                        }
                    }
                }
            }
        },
        'responses': {
            '200': {'description': 'Aluno atualizado com sucesso'},
            '404': {'description': 'Aluno não encontrado'}
        }
    })
    def atualizar_aluno(id):
        aluno = Aluno.query.get(id)
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        data = request.get_json()

        aluno.nome = data.get('nome', aluno.nome)
        aluno.idade = data.get('idade', aluno.idade)
        aluno.turma_id = data.get('turma_id', aluno.turma_id)

        nascimento = data.get('data_nascimento')
        if nascimento:
            try:
                from datetime import datetime
                aluno.data_nascimento = datetime.strptime(nascimento, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'data_nascimento inválida'}), 400

        aluno.nota_primeiro_semestre = data.get('nota_primeiro_semestre', aluno.nota_primeiro_semestre)
        aluno.nota_segundo_semestre = data.get('nota_segundo_semestre', aluno.nota_segundo_semestre)

        if aluno.nota_primeiro_semestre is not None and aluno.nota_segundo_semestre is not None:
            aluno.media_final = round((aluno.nota_primeiro_semestre + aluno.nota_segundo_semestre) / 2, 2)

        db.session.commit()

        return jsonify({'message': 'Aluno atualizado com sucesso'}), 200

    @staticmethod
    @swag_from({
        'tags': ['Alunos'],
        'summary': 'Remove um aluno por ID',
        'parameters': [
            {
                'name': 'id',
                'in': 'path',
                'required': True,
                'schema': {'type': 'integer'}
            }
        ],
        'responses': {
            '204': {'description': 'Aluno removido com sucesso'},
            '404': {'description': 'Aluno não encontrado'}
        }
    })
    def deletar_aluno(id):
        aluno = Aluno.query.get(id)
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        db.session.delete(aluno)
        db.session.commit()
        return '', 204
