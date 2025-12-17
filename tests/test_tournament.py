from src.tournament.tournament import TournamentOptimized

def test_tournament_generation():
    tournament = TournamentOptimized(n_participants=16, t_tables=4, g_per_table=4)
    schedule = tournament.generate_round()
    
    # Ensure that there are 4 groups in the first round (16 participants, 4 tables, 4 players per table)
    assert len(schedule) == 4, "Tournament round generation failed."
