# Rock-Paper-Scissors-pattern-recognition

## Python based Rock Paper Scissors game with adaptive AI pattern recognition, state history tracking, and input validation!

Unlike most RPS scripts that rely on functions such as, `random.choice()`  every round, this engine analyzes your moves and keeps a short memory of them 
and uses two simple (but effective) heuristics once the AI has enough data:

## Pattern repeat detection
If your last two moves were identical, the AI bets that the player will go for the same move and plays the counter.

## Heuristic AI Counter-Play
Humans naturally tend to stick with the move that just won them a round, so the AI assumes that they will repeat the same move
and the AI plays the counter of the last move.

## How It Works
Each round, the AI checks its memory of your recent moves and decides what to play using this order of priority:

1. Not enough round history yet? -> play random (see **Warm-Up Rounds** below).
2. Did you repeat your last move? (`history[-1] == history[-2]`) -> play the counter (**Pattern repeat detection**)
3. Did you win the last round (`p_win == True`)? -> play the counter to your last move (**Heuristic AI Counter-Play**)
4. No pattern detected? -> play random.

**Note** Steps 2 and 3 can overlap, if you win a round and then repeat that same winning move, both conditions are *technically* true.
Since the code checks them in order (`if` / `elif`), only step 2 actually runs. However, it does not change the outcome since both rules
would have picked the same counter move anyway.

## Warm-Up Rounds
For the first two rounds, there are no history checks yet, so the AI will pick a random move. After that it checks if any of the conditions above are true,
if not, it defaults to random selection. 

## How to play
Run:

`python rps.py`

You will get prompted with:

`Rock, Paper or Scissors (or 'restart')?`

Type `rock`, `paper`, or `scissors` (the game takes both upper and lower case characters). Whoever gets 3 points first wins the match.
Ties do not give points to anyone, `DRAW!` will be prompted along with the current score. Typing `restart` at any point of the game will reset
the score, as well as the AI's memory. Anything besides rock, paper, scissors or restart will get rejected with a nudge to try again.

## Technical details
* `cmp_point` / `usr_point` - tracks the score
* `history` - a rolling list of your last moves (capped at 3 recent rounds, trimmed each round) that the prediction logic reads from.
* `p_win` / `c_win` - flags tracking who won the previous round, used for triggering the *Win-Stay heuristic*.
* `rules` - a simple "Who beats who"-map (`scissors` beat `paper`, `paper` beats `rock`, etc.)

## System Requirements
* Python 3.x
* Standard library (`random`)

## Known Issues
Duplicate history entry on the first move. `history.append(player)` runs both inside the warm-up branch and again unconditionally after the win/draw/loss check. 
That means your very first move (or your first move after a restart) gets added to `history` twice, so it briefly looks like you played the same move twice in a row.
This can make the pattern-repeat heuristic trigger one round earlier than it should.

## Find a bug?
If you found an issue or would like to submit an improvement to this project, please submit an issue or PR and reference the issue you created!





