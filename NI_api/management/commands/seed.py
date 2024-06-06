from django.core.management.base import BaseCommand
from NI_api.models import Question, Answer

# python manage.py seed --mode=refresh

""" Clear all data and creates questions """
MODE_REFRESH = 'refresh'

""" Clear all data and do not create any object """
MODE_CLEAR = 'clear'

class Command(BaseCommand):
    help = "seed database for testing and development."

    def add_arguments(self, parser):
        parser.add_argument('--mode', type=str, help="Mode")

    def handle(self, *args, **options):
        self.stdout.write('seeding data...')
        run_seed(self, options['mode'])
        self.stdout.write('done.')


def clear_data():
    """Deletes all the table data"""
    # logger.info("Delete Question instances")
    Question.objects.all().delete()
    Answer.objects.all().delete()


def create_question(id: int):
    # logger.info("Creating question")
    question = Question(
        title="Question Title {}".format(id),
        body="Question Body {}".format(id),
        user_id=1
    )
    question.save()
    # logger.info("{} question created.".format(question))
    return question


def create_answer(question, id):
    # logger.info("Creating answer")
    answer = Answer(
        body="Answer Body {} of question {}".format(id, question.id),
        user_id=1,
        question=question.id
    )
    answer.save()
    # logger.info("{} answer created.".format(answer))
    return answer


def run_seed(self, mode):
    """ Seed database based on mode

    :param mode: refresh / clear 
    :return:
    """
    # Clear data from tables
    clear_data()
    if mode == MODE_CLEAR:
        return

    # Creating 15 questions
    for i in range(15):
        q = create_question(i)
        # Creating 3 answers for each question
        for j in range(3):
            create_answer(q, j)