from flask import request, jsonify
import json
from datetime import timedelta
from dateutil import parser
from flask_jwt_extended import jwt_required,get_jwt_identity
from models import User,db,Chapter,Quiz,Question,Score,Subject
from setup import cache
from ai import generate_report

jwt_valid_token  = lambda f: f
admin_only = lambda f: f

def init_routes(app): 

    #add new question
    @app.route('/api/questions', methods=['POST'])
    @jwt_required()
    @jwt_valid_token
    @admin_only
    def create_question():
        data = request.get_json()
        question = Question(
            question_statement=data['question_statement'],
            option1=data['option1'],
            option2=data['option2'],
            option3=data['option3'],
            option4=data['option4'],
            correct_option=data['correct_option'],
            quiz_id=data['quiz_id']
        )
        db.session.add(question)
        db.session.commit()
        
        return jsonify({
            'id': question.id,
            'question_statement': question.question_statement,
            'option1': question.option1,
            'option2': question.option2,
            'option3': question.option3,
            'option4': question.option4,
            'correct_option': question.correct_option,
            'quiz_id': question.quiz_id
        }), 201                
                
    # quiz specific questions
    @app.route('/api/quizzes/<int:quiz_id>/questions', methods=['GET', 'POST'])
    @jwt_required()
    @jwt_valid_token
    def ques(quiz_id):
        quiz = Quiz.query.get_or_404(quiz_id)
        current_user = get_jwt_identity()
        user = User.query.get(current_user)
        
        if request.method == 'GET':
            questions_data = [{
                'id': q.id,
                'question_statement': q.question_statement,
                'option1': q.option1,
                'option2': q.option2,
                'option3': q.option3,
                'option4': q.option4,
            'correct_option': q.correct_option
            } for q in quiz.questions]
            return jsonify(questions_data)
        
        elif request.method == 'POST':
            @admin_only
            def create_ques():
                data = request.get_json()
                question = Question(
                    question_statement=data['question_statement'],
                    option1=data['option1'],
                    option2=data['option2'],
                    option3=data['option3'],
                    option4=data['option4'],
                    correct_option=data['correct_option'],
                    quiz_id=quiz.id
                )
                db.session.add(question)
                db.session.commit()
                
                return jsonify({
                    'id': question.id,
                    'question_statement': question.question_statement,
                    'option1': question.option1,
                    'option2': question.option2,
                    'option3': question.option3,
                    'option4': question.option4,
                    'correct_option': question.correct_option,
                    'quiz_id': question.quiz_id
                }), 201
            
            return create_question()
        
    @app.route('/api/quizzes/<int:quiz_id>/questions/<int:question_id>', methods=['GET', 'PUT', 'DELETE'])
    @jwt_required()
    @jwt_valid_token
    def ques_operations(quiz_id, question_id):
        question = Question.query.get_or_404(question_id)
        
        if request.method == 'GET':
            return jsonify({
                'id': question.id,
                'question_statement': question.question_statement,
                'option1': question.option1,
                'option2': question.option2,
                'option3': question.option3,
                'option4': question.option4,
                'correct_option': question.correct_option,
                'quiz_id': question.quiz_id
            })
            
        elif request.method == 'PUT':
            @admin_only
            def update_question():
                data = request.get_json()
                question.question_statement = data['question_statement']
                question.option1 = data['option1']
                question.option2 = data['option2']
                question.option3 = data.get('option3', '')
                question.option4 = data.get('option4', '')
                question.correct_option = data['correct_option']
                db.session.commit()
                return jsonify({
                    'id': question.id,
                    'question_statement': question.question_statement,
                    'option1': question.option1,
                    'option2': question.option2,
                    'option3': question.option3,
                    'option4': question.option4,
                    'correct_option': question.correct_option,
                    'quiz_id': question.quiz_id
                })
            
            return update_question()
        
        elif request.method == 'DELETE':
            @admin_only
            def delete_question():
                db.session.delete(question)
                db.session.commit()
                return '', 204
            
            return delete_question()
        
    # score history ai gen ai
    @app.route('/api/scores/<int:score_id>/full_report', methods=['GET'])
    @jwt_required()
    # @jwt_valid_token # Apply necessary auth
    def get_full_quiz_report(score_id):
        # --- Fetch the Score Record ---
        score = Score.query.filter_by(id=score_id).first()
        if not score:
            return jsonify({'message': 'Score record not found'}), 404

        # --- Authorization Check (Optional but Recommended) ---
        # current_user_id = get_jwt_identity()
        # if score.user_id != current_user_id:
        #     return jsonify({'message': 'Forbidden: You do not own this score record'}), 403

        # --- Fetch Associated Data ---
        quiz = Quiz.query.get(score.quiz_id)
        questions = Question.query.filter_by(quiz_id=score.quiz_id).order_by(Question.id).all() # Ensure consistent order
        user = User.query.get(score.user_id)

        if not quiz or not questions:
             return jsonify({'message': 'Associated quiz or question data not found'}), 404

        # --- Reconstruct Question History ---
        quiz_history = []
        try:
            # Use eval carefully or ideally store responses as JSON string in DB
            responses = eval(score.responses)
            if not isinstance(responses, list) or len(responses) != len(questions):
                 print(f"Warning: Response list length mismatch for score {score_id}")
                 # Handle mismatch - maybe pad with null or return error
                 # For simplicity here, we'll proceed but it might lead to index errors
                 # A more robust solution is needed if this happens often.
                 # Pad responses if shorter:
                 if len(responses) < len(questions):
                     responses.extend([None] * (len(questions) - len(responses)))


        except Exception as e:
            print(f"Error parsing responses for score {score_id}: {e}")
            # Return an error or default history
            return jsonify({'message': 'Error processing score responses data'}), 500

        for i, question in enumerate(questions):
             selected_option = responses[i] if i < len(responses) else "Error: Missing Response" # Safety check
             quiz_history.append({
                 'question': question.question_statement,
                 'selected_option': selected_option,
                 'correct_option': question.correct_option
             })

        # --- Parse the AI Report JSON ---
        ai_report_data = None
        if score.ai_report:
            try:
                ai_report_data = json.loads(score.ai_report)
            except json.JSONDecodeError:
                print(f"Error decoding AI report JSON for score {score_id}")
                # Provide a default/error structure if parsing fails
                ai_report_data = {
                    "summary": "Error retrieving AI analysis.",
                    "strengths": [], "weaknesses": [], "suggestions": []
                }
        else:
            # Provide a default structure if no report was stored
            ai_report_data = {
                "summary": "AI analysis was not generated or is unavailable.",
                "strengths": [], "weaknesses": [], "suggestions": []
            }


        # --- Construct the Final Response ---
        full_report = {
            'score_id': score.id,
            'quiz_title': quiz.title,
            'user': user.full_name if user else 'Unknown User',
            'score': score.total_score,
            'timestamp': score.timestamp_of_attempt.isoformat() if score.timestamp_of_attempt else None,
            'questions': quiz_history, # The detailed question breakdown
            'ai_report': ai_report_data # The parsed AI report object
        }

        return jsonify(full_report), 200

   

    @app.route('/api/quizzes/<int:score_id>/user/<string:user>/history', methods=['GET'])
    @jwt_required()
    @jwt_valid_token
    def get_quiz_history(score_id, user):
        
        user = User.query.filter_by(full_name=user).first()
        if not user:
            return jsonify({'message': 'User not found'}), 404
        user_id = user.id
        score = Score.query.filter_by(id=score_id, user_id=user_id).first()
        if not score:
            return jsonify({'message': 'No score found for this quiz and user'}), 404
        quiz_id = score.quiz_id
        quiz = Quiz.query.get_or_404(quiz_id)
        questions = Question.query.filter_by(quiz_id=quiz_id).all()
        
        responses = eval(score.responses)  # Convert string representation of list back to list
        
        quiz_history = []
        for i, question in enumerate(questions):
            quiz_history.append({
                'question': question.question_statement,
                'selected_option': responses[i],
                'correct_option': question.correct_option
            })
        
        return jsonify({
            'quiz_title': quiz.title,
            'score': score.total_score,
            'timestamp': score.timestamp_of_attempt.isoformat(),
            'questions': quiz_history
        })
        

        
    @app.route('/api/leaderboard', methods=['GET'])
    @cache.cached(timeout=120)
    def leaderboard():
        users = User.query.filter(User.role == 'user').all()
        
        leaderboard = [
            {
            'name': user.full_name,
            'score': round(sum(s.total_score for s in Score.query.filter_by(user_id=user.id).all()), 1)
            }
            for user in users
        ]
        
        # desc sort
        leaderboard = sorted(leaderboard, key=lambda x: x['score'], reverse=True)
        
        return jsonify(leaderboard)
        
    
    @app.route('/api/user/<usern>', methods=['GET'])   
    #@cache.cached(timeout=10)
    def get_user_profile(usern):
        
        user = User.query.filter_by(full_name=usern).first()
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        users = User.query.filter(User.role == 'user').all()
        
        leaderboard = [
            {
                'name': user.full_name,
                'score': sum(s.total_score for s in Score.query.filter_by(user_id=user.id).all())
            }
            for user in users
        ]

        # desc sort 
        leaderboard = sorted(leaderboard, key=lambda x: x['score'], reverse=True)
        if not user:
            return jsonify({'message': 'User not found'}), 404
        #user = User.query.get_or_404(uid)
        uid = user.id
        name = user.full_name
        email = user.email
        quiz_count = Score.query.filter_by(user_id=uid).count()
        quiz_attempted = [q.quiz_id for q in Score.query.filter_by(user_id=uid).all()]
        
        chapters_covered = Quiz.query.filter(Quiz.id.in_(quiz_attempted)).distinct(Quiz.chapter_id).count()
        subjects_covered = Chapter.query.filter(Chapter.id.in_([q.chapter_id for q in Quiz.query.filter(Quiz.id.in_(quiz_attempted)).all()])).distinct(Chapter.subject_id).count()
        score_list = [s.total_score for s in Score.query.filter_by(user_id=uid).all()]
        avg_score = sum(score_list) / len(score_list) if score_list else 0
        avg_score = round(avg_score, 1)
        best_score = max(score_list) if score_list else 0
        
        user_rank = next((i+1 for i, u in enumerate(leaderboard) if u['name'] == name), None)
        
        
        return jsonify({
            'name': name,
            'email': email,
            'quiz_count': quiz_count,
            'chapters_covered': chapters_covered,
            'subjects_covered': subjects_covered,
            'average_score': avg_score,
            'best_score': best_score,
            'user_rank': user_rank,
            'all_attempts': len(score_list),
            'total_chapters': Chapter.query.count(),
            'total_subjects': Subject.query.count(),
            'total_quizzes': Quiz.query.count()
        })
        
    @app.route('/api/user/<int:id>', methods=['GET']) 
    @jwt_required()
    @jwt_valid_token
    @admin_only
    def user_data_id(id):
        try :
            
            user = User.query.get_or_404(id)
            uid = user.id
            name = user.full_name
            email = user.email            
            score_list = [s.total_score for s in Score.query.filter_by(user_id=uid).all()]
            avg_score = sum(score_list) / len(score_list) if score_list else 0
            avg_score = round(avg_score, 1)
            best_score = max(score_list) if score_list else 0
            best_score = round(best_score, 1)
            status = user.role == 'user'
            
            return jsonify({
                'name': name,
                'email': email,                            
                'avg_score': avg_score,
                'best_score': best_score,
                'all_attempts': len(score_list),   
                'user_status': status         
            })   
        except Exception as e:
            return jsonify({'error': str(e)}), 500
         
    @app.route('/api/block_user/<int:id>/', methods=['GET'])
    @jwt_required()
    @jwt_valid_token
    @admin_only
    def block_user(id):
        try : 
            user = User.query.get(id)
            if not user:
                return jsonify({'message': 'User not found'}), 404
            user.role = "Blocked"
            db.session.commit()
            return jsonify({'message': 'User blocked'}), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    @app.route('/api/unblock_user/<int:id>/', methods=['GET'])
    @jwt_required()
    @jwt_valid_token
    @admin_only
    def unblock_user(id):
        try : 
            user = User.query.get(id)
            if not user:
                return jsonify({'message': 'User not found'}), 404
            user.role = "user"
            db.session.commit()
            return jsonify({'message': 'User unblocked'}), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
   
    
   
    # new ai report page end points
    @app.route('/api/user/performance-data', methods=['GET'])
    @jwt_required()
    @jwt_valid_token
    @cache.cached(timeout=60)
    def get_user_performance_data():
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404

        # Get all scores for the user
        scores = Score.query.filter_by(user_id=user_id).all()
        
        if not scores:
            return jsonify({
                'user': {
                    'full_name': user.full_name,
                    'email': user.email
                },
                'message': 'No quiz attempts recorded.',
                'raw_data_for_ai': 'No quiz attempts recorded.'
            }), 200

        # Calculate overall performance metrics
        total_score = sum(score.total_score for score in scores)
        overall_average_score = total_score / len(scores) if scores else 0
        
        # Get unique quizzes attempted
        quiz_ids = set(score.quiz_id for score in scores)
        quizzes = Quiz.query.filter(Quiz.id.in_(quiz_ids)).all()
        
        # Get chapters and subjects covered
        chapter_ids = set(quiz.chapter_id for quiz in quizzes)
        chapters = Chapter.query.filter(Chapter.id.in_(chapter_ids)).all()
        
        subject_ids = set(chapter.subject_id for chapter in chapters)
        subjects = Subject.query.filter(Subject.id.in_(subject_ids)).all()
        
        # Calculate per-chapter performance
        chapter_performance = {}
        for chapter in chapters:
            chapter_quizzes = [quiz for quiz in quizzes if quiz.chapter_id == chapter.id]
            chapter_quiz_ids = [quiz.id for quiz in chapter_quizzes]
            chapter_scores = [score for score in scores if score.quiz_id in chapter_quiz_ids]
            
            if chapter_scores:
                avg_score = sum(score.total_score for score in chapter_scores) / len(chapter_scores)
                last_attempt = max(score.timestamp_of_attempt for score in chapter_scores)
                
                subject = next((s for s in subjects if s.id == chapter.subject_id), None)
                subject_name = subject.name if subject else "Unknown Subject"
                
                chapter_performance[chapter.id] = {
                    'chapter_id': chapter.id,
                    'chapter_name': chapter.name,
                    'subject_id': chapter.subject_id,
                    'subject_name': subject_name,
                    'average_score': avg_score,
                    'quizzes_taken': len(chapter_scores),
                    'last_attempt': last_attempt.isoformat()
                }
        
        # Sort chapters by performance (weakest first)
        weakest_chapters = sorted(
            chapter_performance.values(),
            key=lambda x: x['average_score']
        )
        
        # Prepare raw data for AI analysis
        raw_data = f"""
        User: {user.full_name}
        Total Quiz Attempts: {len(scores)}
        Overall Average Score: {overall_average_score:.2f}%
        
        Chapter Performance:
        {', '.join(f"{chapter['chapter_name']} ({chapter['subject_name']}): {chapter['average_score']:.2f}% ({chapter['quizzes_taken']} attempts)" for chapter in chapter_performance.values())}
        
        Recent Scores:
        {', '.join(f"Quiz {score.quiz_id}: {score.total_score:.2f}%" for score in sorted(scores, key=lambda x: x.timestamp_of_attempt, reverse=True)[:5])}
        """
        
        # Prepare the response
        response_data = {
            'user': {
                'full_name': user.full_name,
                'email': user.email
            },
            'performance': {
                'quizzes_taken': len(scores),
                'overall_average_score': overall_average_score,
                'total_study_time_seconds': sum(score.total_score for score in scores) * 60, # Estimate study time
            },
            'breakdown': {
                'weakest_chapters': weakest_chapters[:5],  # Top 5 weakest chapters
            },
            'raw_data_for_ai': raw_data
        }
        
        return jsonify(response_data), 200


