"""
White Elephant Game Simulation

ASSIGNMENT: Person 3
Simulates 1000+ White Elephant games with stealing mechanics.
"""

""" 
The below is not working for me, so I copy and paste it in: 
from typing import List, Dict
from models.preferences import UserPreference
from models.responses import RulesetStats, UserStats
import random
"""

"""
Pydantic models for user preferences.
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import List


class UserPreference(BaseModel):
    """
    User preference data for gift exchange matching.

    All preference scores are on a 1-5 scale.
    """
    user_id: str = Field(..., description="UUID of the user")

    # Gift preference criteria (both giving and receiving perspectives)
    preference_practicality_giving: int = Field(ge=1, le=5, description="How practical gifts user likes to give (1-5)")
    preference_practicality_receiving: int = Field(ge=1, le=5, description="How practical gifts user likes to receive (1-5)")
    preference_novelty_giving: int = Field(ge=1, le=5, description="How novel/unique gifts user likes to give (1-5)")
    preference_novelty_receiving: int = Field(ge=1, le=5, description="How novel/unique gifts user likes to receive (1-5)")
    preference_thoughtfulness_giving: int = Field(ge=1, le=5, description="How thoughtful gifts user likes to give (1-5)")
    preference_thoughtfulness_receiving: int = Field(ge=1, le=5, description="How thoughtful gifts user likes to receive (1-5)")

    # Interest-based preferences
    preferred_interests: List[str] = Field(default_factory=list, description="List of interests (e.g., 'Coffee', 'Hiking')")

    # White Elephant specific preferences
    we_hate_being_stolen_from: int = Field(ge=1, le=5, description="How much user dislikes being stolen from (1-5)")
    we_enjoy_stealing: int = Field(ge=1, le=5, description="How much user enjoys stealing (1-5)")

    # Exclusions
    exclusions: List[str] = Field(default_factory=list, description="List of user IDs to exclude from matching")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "user_id": "uuid_user_1",
                "preference_practicality_giving": 4,
                "preference_practicality_receiving": 3,
                "preference_novelty_giving": 5,
                "preference_novelty_receiving": 2,
                "preference_thoughtfulness_giving": 3,
                "preference_thoughtfulness_receiving": 5,
                "preferred_interests": ["Coffee", "Tech", "Books"],
                "we_hate_being_stolen_from": 2,
                "we_enjoy_stealing": 4,
                "exclusions": ["uuid_user_5"]
            }
        }
    )

    """
Pydantic models for API responses.
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import Dict, List, Optional, Any
from datetime import datetime


class UserStats(BaseModel):
    """Statistics for an individual user."""
    expected_utility: Optional[float] = Field(None, description="Expected utility for this user")
    variance: Optional[float] = Field(None, description="Variance in utility")
    avg_utility: Optional[float] = Field(None, description="Average utility (for simulations)")
    utility_standard_deviation: Optional[float] = Field(None, description="Standard deviation of utility")
    times_stolen_from_pct: Optional[float] = Field(None, description="Percentage of times stolen from (White Elephant)")
    times_stole_pct: Optional[float] = Field(None, description="Percentage of times stole (White Elephant)")


class RulesetStats(BaseModel):
    """Statistics for one matching algorithm/ruleset."""
    group_satisfaction_score: float = Field(..., description="Overall group satisfaction")
    group_fairness_score: float = Field(..., description="Fairness metric (lower variance = more fair)")
    min_utility: Optional[float] = Field(None, description="Minimum utility score")
    max_utility: Optional[float] = Field(None, description="Maximum utility score")
    std_dev: float = Field(..., description="Standard deviation of utilities")
    user_stats: Dict[str, UserStats] = Field(default_factory=dict, description="Per-user statistics")

    # White Elephant specific
    avg_steals_per_game: Optional[float] = Field(None, description="Average steals per game (White Elephant)")
    max_steals_observed: Optional[int] = Field(None, description="Max steals observed (White Elephant)")
    simulations_run: Optional[int] = Field(None, description="Number of simulations run (White Elephant)")

import random

def calculate_statistics(preferences: List[UserPreference], num_simulations: int = 1000) -> RulesetStats:
    """
    Run multiple White Elephant game simulations and return aggregate statistics.

    Game Mechanics:
    1. Each turn, player can either:
       - Open a new gift
       - Steal an already-opened gift from someone else
    2. Players choose gifts based on best utility fit
       - Suggested: Use practicality + novelty for gift selection
       - Implementer has flexibility to adjust this
    3. Happiness is calculated separately from decision-making:
       - Base utility from the gift they end up with
       - MINUS penalty from we_hate_being_stolen_from (if stolen from)
       - PLUS bonus from we_enjoy_stealing (if they stole)

    Args:
        preferences: List of user preference objects
        num_simulations: Number of game simulations to run (default 1000)

    Returns:
        RulesetStats object with:
        - group_satisfaction_score: Average satisfaction across all simulations
        - group_fairness_score: Fairness based on variance
        - std_dev: Standard deviation of utilities across simulations
        - avg_steals_per_game: Average number of steals per game
        - max_steals_observed: Maximum steals in any single game
        - simulations_run: Number of simulations actually run
        - user_stats: Per-user aggregate statistics

    TODO: Person 3 to implement
    Steps:
    1. Run num_simulations games with randomized play orders
    2. In each game:
       - Simulate player decisions (steal or open based on utility)
       - Track who stole and who was stolen from
       - Calculate final happiness including stealing modifiers
    3. Aggregate results across all simulations
    4. Return statistics

    Design decisions for implementer:
    - How to calculate gift utility (practicality + novelty suggested)
    - How much weight to give stealing modifiers
    - Stealing rules (max steals per item, etc.)
    """
    # PLACEHOLDER IMPLEMENTATION
    user_stats = {}
    for pref in preferences:
        user_stats[pref.user_id] = UserStats(
            avg_utility=6.0,
            utility_standard_deviation=1.5,
            times_stolen_from_pct=0.25,
            times_stole_pct=0.20
        )

    return RulesetStats(
        group_satisfaction_score=6.0,
        group_fairness_score=7.0,
        std_dev=1.8,
        avg_steals_per_game=8.5,
        max_steals_observed=15,
        simulations_run=num_simulations,
        user_stats=user_stats
    )

def generate_play_order(preferences: List[UserPreference], seed: int = None) -> List[str]:
    """
    Generate a randomized play order for the actual White Elephant game.

    This is used by /finalize_group to give the admin a random order
    for the actual game play.

    Args:
        preferences: List of user preference objects
        seed: Random seed for reproducibility (optional)

    Returns:
        List of user_ids in randomized play order

    TODO: Person 3 to implement
    Hint: Simply shuffle the user IDs randomly
    """
    # PLACEHOLDER IMPLEMENTATION
    if seed is not None:
        random.seed(seed)

    user_ids = [pref.user_id for pref in preferences]
    random.shuffle(user_ids)
    return user_ids

def happiness_calculator(preferences: UserPreference, gift_status): 
    # happiness calculator: 
        # 1. find the distance between receiver's preferred novelty and giver's gift's novelty (gift_novelty - preferred_novelty)
        # 2. find the distance between receiver's preferred practicality and the giver's gift practicality (gift_practicality - preferred_practicality)
        # 3a. if the preferences and the gifts are exactly the same (the distances are 0), receiver's happiness = 9 (arbitrary number lmao. great, but leaves room for unexpected happiness) 
        # 3b. for every point above (gift > preferred), +1 to receiver's happiness. stop if receiver's happiness reaches 10 (max happiness) 
        # 3c. for every point below (gift < preferred), -1 from receiver's happiness. stop if receiver's happiness reaches 0 (no negative happiness) 

    novelty_distance = preferences.preference_novelty_receiving - gift_status["novelty"]
    practicality_distance = preferences.preference_practicality_giving - gift_status["practicality"]
    
    if novelty_distance == 0 and practicality_distance == 0: 
        happiness = 9 
        
    else: 
        happiness = 5 + novelty_distance + practicality_distance 
    
    return max(0, min(10, happiness))

def open_new_gift(user_id, gift_status, assignments, member_stats, prefs_by_id):
    # helper function that repeats the steps associated with opening a new gift:  
    available_gifts = [gift for gift, status in gift_status.items() if status["opened"] == 0 and status["stolen"] <= 3]
    chosen_gift = random.choice(available_gifts)
     # later: make sure they can't randomly choose their own gift 
    gift_status[chosen_gift]["opened"] = 1 
    assignments[user_id] = chosen_gift
    member_stats[user_id]["my_turn"] = 0 
    member_stats[user_id]["happiness"] = happiness_calculator(prefs_by_id[user_id], gift_status[chosen_gift])

def choose_best_steal_target(user_id, prefs_by_id, gift_status): 

    best_gift = None 
    best_score = -1
    prefs = prefs_by_id[user_id]

    available_gifts = [gift for gift, status in gift_status.items() if status["opened"] == 1 and status["stolen"] <= 3]
    for gift in available_gifts: 
        base_score = happiness_calculator(prefs, gift_status[gift])
        score_with_bonus = base_score + prefs.we_enjoy_stealing
        if score_with_bonus > best_score: 
            best_score = score_with_bonus 
            best_gift = gift 
    
    return best_gift, best_score

def steal_gift(thief, gift, assignments, member_stats, gift_status, prefs_by_id): 
    victim = next(person for person, g in assignments.items() if g == gift)
       
    assignments[thief] = gift 
    assignments[victim] = None
    member_stats[thief]["happiness"] = happiness_calculator(prefs_by_id[thief], gift_status[gift])
        
    member_stats[thief]["steal"] += 1
    member_stats[victim]["stolen"] += 1 
    gift_status[gift]["stolen"] += 1 

    member_stats[victim]["my_turn"] = 1 
    member_stats[victim]["happiness"] = 5 
    member_stats[thief]["my_turn"] = 0 
    
    return victim

def simulate_single_game(preferences: List[UserPreference]) -> Dict:
    """
    Internal helper to simulate a single White Elephant game.

    Returns game results including:
    - Final gift assignments
    - Who stole from whom
    - Number of steals
    - Individual happiness scores

    TODO: Person 3 to implement
    This is the core game simulation logic.
    """

    prefs_by_id = {p.user_id: p for p in test_prefs}

    # note: novelty and practicality are scored on a range from 0-5 (?) 
    
    # initialize overall steal count of 0 
    steals = 0 

    # make a dict with members as keys, with values of:
        # happiness of 5 to begin with (the range will be 0-10)
        # hypothetical happiness of 5 to begin with (the range will be 0-10) 
        # how many times a player steals (starting at 0)
        # how many times a player was stolen from and was stolen from? (starting at 0)
        # if they need to go (starts at 1, -1 when they go, and +1 when they are stolen from) 

    member_stats = {} 
    for pref in preferences:
        member_stats[pref.user_id] = { 
            "happiness": 5, 
            "steal": 0, 
            "stolen": 0, 
            "my_turn": 1
        }
    
    # make a dict with the gift that was the last stolen one (player: previous gift)

    # make a dict with the status of each gift? gift: novelty, practicality, opened/unopened, stolen/not stolen 
        # rule: gift can only be stolen 3 times.
        # rule: gifts that are unopened cannot be stolen 
        # rule: you cannot immediately steal back the gift that was stolen from you 
    gift_status = {} 
    for pref in preferences: 
        gift_name = f"{pref.user_id}'s gift"
        gift_status[gift_name] = {
            "novelty": pref.preference_novelty_giving, 
            "practicality": pref.preference_practicality_giving, 
            "opened": 0, 
            "stolen": 0 
        }
    
    assignments = {} 
    for pref in preferences: 
        assignments[pref.user_id] = None

    # player #1 must open a gift (only option) 
        # 1. assign the giver's gift to player #1 in the dict 
        # 2. recalculate player #1 happiness using happiness calculator
        # 3. -1 to my_turn, making it 0
    
    # while all my_turn for for every player is not equal to 0: 
        # if it's the first player's first turn: 
            # only option is to open the gift,  so use the open new gift helper function
        # else (not player 1)
            # calculate the hypothetical happiness 
            # if the hypothetical happiness is greater than 5, then steal the gift and do all the associated steps 
            # else, open a gift using the helper function 

    play_queue = generate_play_order(preferences)
    while play_queue: 
        current = play_queue.pop(0) 
        if member_stats[current]["my_turn"] == 0: 
            continue
        if not any(st["opened"] == 1 for st in gift_status.values()):
            open_new_gift(current, gift_status, assignments, member_stats, prefs_by_id)
        else: 
            best_gift, best_score = choose_best_steal_target(current, prefs_by_id, gift_status)
            if best_gift is None or best_score <= 5:
                open_new_gift(current, gift_status, assignments, member_stats, prefs_by_id)
            else: 
                victim = steal_gift(current, best_gift, assignments, member_stats, gift_status, prefs_by_id)
                steals += 1 
                play_queue.insert(0, victim)

    # remaining players have the choice between opening or stealing, so for the current player: 
        # 1. recalculate hypothetical happiness: 
            # for every gift that is opened and steal =< 3 and was not the gift that was last stolen from the player (if that applies), use the happiness calculator 
                # only keep the highest hypothetical happiness as the final 
                # add bonus of we_enjoy_stealing to their highest hypothetical happiness 
            # if there are no gifts that meet that critera (open and steal =< 3), then automatically go to 2b (pick a new gift)
        # 2a. if hypothetical happiness > 5, steal from the player that has that gift  
            # assign the stolen gift to the current player in the dict 
            # recalculate the current player happiness by equating it to hypothetical happiness 
            # +1 to the overall steal count 
            # +1 to the current player's steal count, the player whose gift was stolen's stolen count, and the status of the gift's stolen count
            # update player: previous gift
            # player whose gift was stolen's happiness returns to 5
        # 2b. if hypothetical happiness =< 5, pick a new gift 
            # assign the giver's gift to the current player in the dict 
            # recalculate the current player happiness using happiness calculator 
        # 3. -1 to my_turn, making it 0 

    # start from the beginning of the dict. the first person who has my_turn = 1, they get to go 
    # repeat steps 1-3 under "remaining players have the choice between opening or stealing..." until my_turn for everyone is 0 

    # recalculate happiness scores by now subtracting how much people disliked being stolen from 
        # if stolen > 0, then minus penalty from we_hate_being_stolen_from (the lowest happiness can go is 0)

    # return the final gift assignment 
    # return steal count and stolen count for each player 
    # return overall number of steals 
    # return the final and individual happiness score for each player

    # questions i have / things to think about: 
        # should perfect match = 9 or is there a "better" number? 
        # does the further the distance --> the more happy/unhappy people are? currently, i have +1/-1 for every step above/below, when it is probably not linear in reality? 
        # what happens if hypothetical happiness is the same across multiple gifts? choose one randomly? or what other way to tie break? 
        # i mix the we_enjoy_to_steal within the formula to decide whether to steal or not. i do not include it at the end if their end gift was not the gift that they stole. 
        # in contrast, i keep the we_hate_being_stolen_from until the end, because i don't think that influences someone's decision whether to steal or not. 
        # does that logic make sense? should i calculate we_enjoy_to_steal in the end happiness, even if they do not end up with the gift they stole? 

    # PLACEHOLDER
    return {
        "assignments": assignments,
        "steals": steals,
        "happiness": member_stats
    }


# test data
test_prefs = [
    UserPreference(
        user_id="alice",
        preference_practicality_giving=4,
        preference_practicality_receiving=3,
        preference_novelty_giving=5,
        preference_novelty_receiving=2,
        preference_thoughtfulness_giving=1, 
        preference_thoughtfulness_receiving=1, 
        we_hate_being_stolen_from=2,
        we_enjoy_stealing=4,
    ),
    UserPreference(
        user_id="bob",
        preference_practicality_giving=3,
        preference_practicality_receiving=4,
        preference_novelty_giving=2,
        preference_novelty_receiving=5,
        preference_thoughtfulness_giving=1, 
        preference_thoughtfulness_receiving=1, 
        we_hate_being_stolen_from=3,
        we_enjoy_stealing=2,
    ),
    UserPreference(
        user_id="carol",
        preference_practicality_giving=5,
        preference_practicality_receiving=5,
        preference_novelty_giving=3,
        preference_novelty_receiving=4,
        preference_thoughtfulness_giving=1, 
        preference_thoughtfulness_receiving=1, 
        we_hate_being_stolen_from=1,
        we_enjoy_stealing=5,
    )
]

# test = simulate_single_game(test_prefs)
# print(test)