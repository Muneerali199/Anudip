class Team:
    def __init__(self, team_id, name):
        self.team_id = team_id
        self.name = name
        self.matches_played = 0
        self.wins = 0
        self.losses = 0
        self.draws = 0
        self.points = 0
        self.goals_for = 0
        self.goals_against = 0

    def goal_difference(self):
        return self.goals_for - self.goals_against

    def update_stats(self, gf, ga, result):
        self.matches_played += 1
        self.goals_for += gf
        self.goals_against += ga
        if result == 'win':
            self.wins += 1
            self.points += 3
        elif result == 'loss':
            self.losses += 1
        elif result == 'draw':
            self.draws += 1
            self.points += 1


class Match:
    def __init__(self, match_id, team1_id, team2_id, score1, score2):
        self.match_id = match_id
        self.team1_id = team1_id
        self.team2_id = team2_id
        self.score1 = score1
        self.score2 = score2


class SportsTournament:
    def __init__(self):
        self.teams = {}
        self.matches = []

    def add_team(self, team_id, name):
        self.teams[team_id] = Team(team_id, name)
        print(f"Team '{name}' added!")

    def record_match(self, team1_id, team2_id, score1, score2):
        if team1_id not in self.teams or team2_id not in self.teams:
            print("One or both teams not found!")
            return

        match_id = len(self.matches) + 1
        match = Match(match_id, team1_id, team2_id, score1, score2)
        self.matches.append(match)

        team1 = self.teams[team1_id]
        team2 = self.teams[team2_id]

        if score1 > score2:
            team1.update_stats(score1, score2, 'win')
            team2.update_stats(score2, score1, 'loss')
        elif score2 > score1:
            team1.update_stats(score1, score2, 'loss')
            team2.update_stats(score2, score1, 'win')
        else:
            team1.update_stats(score1, score2, 'draw')
            team2.update_stats(score2, score1, 'draw')

        print(f"Match recorded: {team1.name} {score1} - {score2} {team2.name}")

    def show_point_table(self):
        sorted_teams = sorted(self.teams.values(), key=lambda t: (-t.points, -t.goal_difference(), -t.goals_for))
        
        print(f"\n{'Pos':<4} {'Team':<20} {'MP':<4} {'W':<4} {'D':<4} {'L':<4} {'GF':<4} {'GA':<4} {'GD':<4} {'Pts':<4}")
        print("-" * 65)
        
        for pos, team in enumerate(sorted_teams, 1):
            print(f"{pos:<4} {team.name:<20} {team.matches_played:<4} {team.wins:<4} {team.draws:<4} {team.losses:<4} {team.goals_for:<4} {team.goals_against:<4} {team.goal_difference():<4} {team.points:<4}")

    def show_match_history(self):
        print(f"\n{'Match':<6} {'Team 1':<15} {'Score':<10} {'Team 2':<15}")
        print("-" * 50)
        for m in self.matches:
            t1 = self.teams[m.team1_id].name
            t2 = self.teams[m.team2_id].name
            print(f"{m.match_id:<6} {t1:<15} {m.score1} - {m.score2:<4} {t2:<15}")

    def show_team_stats(self, team_id):
        if team_id in self.teams:
            t = self.teams[team_id]
            print(f"\n--- {t.name} Statistics ---")
            print(f"Matches Played: {t.matches_played}")
            print(f"Wins: {t.wins}")
            print(f"Draws: {t.draws}")
            print(f"Losses: {t.losses}")
            print(f"Goals For: {t.goals_for}")
            print(f"Goals Against: {t.goals_against}")
            print(f"Goal Difference: {t.goal_difference()}")
            print(f"Points: {t.points}")
        else:
            print("Team not found!")

    def get_leaderboard(self, top_n=3):
        sorted_teams = sorted(self.teams.values(), key=lambda t: (-t.points, -t.goal_difference()))
        return sorted_teams[:top_n]

    def run(self):
        while True:
            print("\n=== Sports Tournament Point Table ===")
            print("1. Add Team")
            print("2. Record Match Result")
            print("3. View Point Table")
            print("4. View Match History")
            print("5. View Team Statistics")
            print("6. Show Top Teams")
            print("7. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                team_id = input("Team ID: ")
                name = input("Team Name: ")
                self.add_team(team_id, name)
            elif choice == '2':
                t1 = input("Team 1 ID: ")
                t2 = input("Team 2 ID: ")
                try:
                    s1 = int(input("Team 1 Score: "))
                    s2 = int(input("Team 2 Score: "))
                    self.record_match(t1, t2, s1, s2)
                except ValueError:
                    print("Invalid score!")
            elif choice == '3':
                self.show_point_table()
            elif choice == '4':
                self.show_match_history()
            elif choice == '5':
                team_id = input("Team ID: ")
                self.show_team_stats(team_id)
            elif choice == '6':
                leaders = self.get_leaderboard()
                print("\n--- Top Teams ---")
                for i, t in enumerate(leaders, 1):
                    print(f"{i}. {t.name}: {t.points} points")
            elif choice == '7':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    tournament = SportsTournament()
    tournament.run()
