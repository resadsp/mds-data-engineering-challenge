import random

class TournamentOptimized:
    """
    Class for tournament scheduling and optimization. It tries to minimize the number of repeat
    matchups, ensuring players face as many different opponents as possible.
    """
    def __init__(self, n_participants, t_tables, g_per_table):
        """
        Initializes the tournament with participants, tables, and players per table.
        :param n_participants: Total number of participants in the tournament.
        :param t_tables: Number of tables in the tournament.
        :param g_per_table: Number of participants per table.
        """
        self.n_participants = n_participants
        self.t_tables = t_tables
        self.g_per_table = g_per_table
        self.participants = list(range(1, n_participants + 1))
    
    def generate_round(self):
        """
        Generate a round of the tournament, dividing participants into tables.
        """
        random.shuffle(self.participants)
        round_schedule = []
        for i in range(0, len(self.participants), self.g_per_table):
            round_schedule.append(self.participants[i:i + self.g_per_table])
        return round_schedule
