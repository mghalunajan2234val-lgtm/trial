import random
import time
import datetime

class BehavioralExperiment:
    def __init__(self):
        self.conditions = ['control', 'high_brainscrolling']
        self.participant_condition = None
        self.time_started = None
        self.time_ended = None

    def assign_participant(self):
        self.participant_condition = random.choice(self.conditions)
        print(f'Participant assigned to condition: {self.participant_condition}')

    def start_timing(self):
        self.time_started = datetime.datetime.utcnow()
        print(f'Time started: {self.time_started}')

    def end_timing(self):
        self.time_ended = datetime.datetime.utcnow()
        print(f'Time ended: {self.time_ended}')

    def passage_reading_task(self):
        print('Participant is reading the passage...')
        time.sleep(3)  # Simulating the reading time

    def administer_quiz(self):
        print('Administering quiz...')
        quiz_answers = {'q1': 'a', 'q2': 'b', 'q3': 'c'}  # Sample answers
        return quiz_answers

    def collect_data(self):
        data = {
            'condition': self.participant_condition,
            'time_started': self.time_started,
            'time_ended': self.time_ended,
        }
        print('Data collected:', data)
        return data

if __name__ == '__main__':
    experiment = BehavioralExperiment()
    experiment.assign_participant()
    experiment.start_timing()
    experiment.passage_reading_task()
    experiment.end_timing()
    quiz_data = experiment.administer_quiz()
    experiment.collect_data()  
