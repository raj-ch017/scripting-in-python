"""

Course 3, Project: Analyzing Baseball Data

Write six functions that find the top baseball players for a batting statistic,
either in one year or over their whole careers:

1. filter_by_year            - keep only the statistics from one year
2. top_player_ids            - the IDs and statistics of the top players
3. lookup_player_names       - turn IDs and statistics into readable lines
4. compute_top_stats_year    - the top players of one year
5. aggregate_by_player_id    - add up each player's statistics over the years
6. compute_top_stats_career  - the top players over their whole careers

The info dictionary holds the file names, the separator and quote characters,
and the column names, so none of them are written inside the functions.

The three batting formulas were provided by the course.

Author: Rajdeep Chakraborty (@raj-ch017)

"""

import os

from reading_writing_csv_files import read_csv_as_list_dict

# provided by the course: batting formulas

# typical cutoff used for official statistics
MINIMUM_AB = 500

def batting_average(info, batting_stats):
    """
    
    inputs:
      
      * info          - baseball data information dictionary
      * batting_stats - dictionary of batting statistics

    outputs:
      
      The batting average as a float.
      Returns 0 if the player has fewer than MINIMUM_AB at-bats.
      
    """
    hits = float(batting_stats[info["hits"]])
    at_bats = float(batting_stats[info["atbats"]])
    
    if at_bats >= MINIMUM_AB:
        return hits / at_bats
        
    else:
        return 0

def onbase_percentage(info, batting_stats):
    """
    
    inputs:
      
      * info          - baseball data information dictionary
      * batting_stats - dictionary of batting statistics

    outputs:
      
      The on-base percentage as a float.
      Returns 0 if the player has fewer than MINIMUM_AB at-bats.
      
    """
    hits = float(batting_stats[info["hits"]])
    at_bats = float(batting_stats[info["atbats"]])
    walks = float(batting_stats[info["walks"]])
    
    if at_bats >= MINIMUM_AB:
        return (hits + walks) / (at_bats + walks)
        
    else:
        return 0

def slugging_percentage(info, batting_stats):
    """
    
    inputs:
      
      * info          - baseball data information dictionary
      * batting_stats - dictionary of batting statistics

    outputs:
      
      The slugging percentage as a float.
      Returns 0 if the player has fewer than MINIMUM_AB at-bats.
      
    """
    hits = float(batting_stats[info["hits"]])
    doubles = float(batting_stats[info["doubles"]])
    triples = float(batting_stats[info["triples"]])
    home_runs = float(batting_stats[info["homeruns"]])
    singles = hits - doubles - triples - home_runs
    at_bats = float(batting_stats[info["atbats"]])
    
    if at_bats >= MINIMUM_AB:
        return (singles + 2 * doubles + 3 * triples + 4 * home_runs) / at_bats
        
    else:
        return 0

# part 1: top batting statistics by year

def filter_by_year(statistics, year, yearid):
    """
    
    inputs:
      
      * statistics - list of batting statistics dictionaries
      * year       - year to filter by
      * yearid     - year ID field in statistics

    outputs:
      
      A list of the batting statistics dictionaries that are from
      the input year.
      
    """
    str_year = str(year)
    filter_list = []
    
    for player_stats in statistics:
        if player_stats[yearid] == str_year:
            filter_list.append(player_stats)
    
    return filter_list

def top_player_ids(info, statistics, formula, numplayers):
    """
    
    inputs:
      
      * info       - baseball data information dictionary
      * statistics - list of batting statistics dictionaries
      * formula    - function that takes an info dictionary and a batting statistics dictionary, and computes a statistic
      * numplayers - number of top players to return

    outputs:
      
      A list of tuples with the player ID and the statistic computed by
      formula, for the top numplayers players, in decreasing order of
      the statistic.
      
    """
    stat_list = []
    
    for player_stats in statistics:
        stat = formula(info, player_stats)
        stat_list.append((player_stats[info["playerid"]], stat))
    
    stat_list.sort(key=lambda id_and_stat: id_and_stat[1], reverse=True)
    
    return stat_list[:numplayers]

def lookup_player_names(info, top_ids_and_stats):
    """
    
    inputs:
      
      * info              - baseball data information dictionary
      * top_ids_and_stats - list of tuples containing player IDs and computed statistics

    outputs:
      
      A list of strings of the form "x.xxx --- FirstName LastName", where
      "x.xxx" is the statistic and "FirstName LastName" is the name of
      the player with that player ID.
      
    """
    name_list = []
    master_list = read_csv_as_list_dict(info["masterfile"], info["separator"], info["quote"])
    
    for top_id, stat in top_ids_and_stats:
        for player in master_list:
            if player[info["playerid"]] == top_id:
                name_first = player[info["firstname"]]
                name_last = player[info["lastname"]]
        
        str_stat = "{0:.3f}".format(stat)
        name_list.append("{} --- {} {}".format(str_stat, name_first, name_last))
    
    return name_list

def compute_top_stats_year(info, formula, numplayers, year):
    """
    
    inputs:
      
      * info       - baseball data information dictionary
      * formula    - function that takes an info dictionary and a batting statistics dictionary, and computes a statistic
      * numplayers - number of top players to return
      * year       - year to compute top statistics for

    outputs:
      
      A list of strings for the top numplayers players in the given
      year, according to the given formula.
      
    """
    batting_list = read_csv_as_list_dict(info["battingfile"], info["separator"], info["quote"])
    filter_list = filter_by_year(batting_list, year, info["yearid"])
    top_list = top_player_ids(info, filter_list, formula, numplayers)
    
    return lookup_player_names(info, top_list)

# part 2: top batting statistics by career

def aggregate_by_player_id(statistics, playerid, fields):
    """
    
    inputs:
      
      * statistics - list of batting statistics dictionaries
      * playerid   - player ID field name
      * fields     - list of fields to aggregate

    outputs:
      
      A nested dictionary whose keys are player IDs and whose values are
      dictionaries of aggregated statistics. Only the fields in the
      fields input are added up.
      
    """
    career_dict = {}
    
    for player_stats in statistics:
        player_id = player_stats[playerid]
        
        if player_id in career_dict:
            for field in fields:
                career_dict[player_id][field] += int(player_stats[field])
                
        else:
            career_dict[player_id] = {playerid: player_id}
            
            for field in fields:
                career_dict[player_id][field] = int(player_stats[field])
    
    return career_dict

def compute_top_stats_career(info, formula, numplayers):
    """
    
    inputs:
      
      * info       - baseball data information dictionary
      * formula    - function that takes an info dictionary and a batting statistics dictionary, and computes a statistic
      * numplayers - number of top players to return

    outputs:
      
      A list of strings for the top numplayers players over their whole
      careers, according to the given formula.
      
    """
    batting_list = read_csv_as_list_dict(info["battingfile"], info["separator"], info["quote"])
    career_dict = aggregate_by_player_id(batting_list, info["playerid"], info["battingfields"])
    career_list = list(career_dict.values())
    top_list = top_player_ids(info, career_list, formula, numplayers)
    
    return lookup_player_names(info, top_list)

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    
    baseball_info = {
        "masterfile": os.path.join(data_folder, "Master_2016.csv"),
        "battingfile": os.path.join(data_folder, "Batting_2016.csv"),
        "separator": ",",
        "quote": '"',
        "playerid": "playerID",
        "firstname": "nameFirst",
        "lastname": "nameLast",
        "yearid": "yearID",
        "atbats": "AB",
        "hits": "H",
        "doubles": "2B",
        "triples": "3B",
        "homeruns": "HR",
        "walks": "BB",
        "battingfields": ["AB", "H", "2B", "3B", "HR", "BB"]
    }
    
    print("Top 5 batting averages in 2016")
    
    for line in compute_top_stats_year(baseball_info, batting_average, 5, 2016):
        print(line)
    
    print()
    print("Top 5 career slugging percentages")
    
    for line in compute_top_stats_career(baseball_info, slugging_percentage, 5):
        print(line)
