# 🎮 Rock Paper Scissors Game

A classic Rock-Paper-Scissors game built with Python. Play against the computer and test your strategy!

## 🎯 Game Overview

The timeless game of Rock-Paper-Scissors:
- **Rock** beats Scissors
- **Scissors** beats Paper
- **Paper** beats Rock
- Same choice = Tie

Play against an intelligent computer opponent and see who comes out on top!

## ✨ Features

### Core Gameplay
- **Interactive Gameplay** - Player vs Computer
- **Random Computer Choice** - Unpredictable AI opponent
- **Score Tracking** - Keep track of wins, losses, and ties
- **Best of N Games** - Play multiple rounds
- **Win Percentage** - See your overall performance

### Enhanced Features
- **Difficulty Levels**
  - Easy: Random choices
  - Medium: Strategic responses
  - Hard: Predictive AI

- **Game Statistics**
  - Total games played
  - Wins, losses, ties
  - Win percentage
  - Streak tracking

- **Replay System**
  - Play multiple rounds
  - Reset scores
  - View game history

## 📦 Technologies Used

- **Python 3.x** - Core language
- **Random Module** - AI choice generation
- **Tkinter** (Optional) - GUI interface
- **Collections** (Optional) - Statistics tracking

## 📁 Project Structure

```
Rock-Paper-Scissors-Game/
├── game.py                    # Main game logic
├── gui_game.py               # GUI version (optional)
├── ai.py                     # AI logic
├── config.py                 # Configuration
├── test_game.py              # Unit tests
├── requirements.txt          # Dependencies
└── README.md                 # Documentation
```

## 🚀 Getting Started

### Prerequisites

```
Python 3.6+
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Furqan-Ahmed2006/Rock-Paper-Scissors-Game.git
cd Rock-Paper-Scissors-Game
```

2. **Run the game**
```bash
python game.py
```

### GUI Version (if available)

```bash
python gui_game.py
```

## 🎮 How to Play

### Command Line Version

```
Welcome to Rock, Paper, Scissors!

Round 1
Choose: (rock/paper/scissors): rock
You chose: Rock
Computer chose: Scissors
You win this round! 🎉

Score: You 1 - Computer 0

Play again? (yes/no): yes

Round 2
Choose: (rock/paper/scissors): paper
You chose: Paper
Computer chose: Paper
It's a tie! 🤝

Score: You 1 - Computer 0 - Ties 1

Continue? (yes/no): no

Final Score:
You: 1 win
Computer: 0 wins
Ties: 1

You win the game! Congratulations! 🏆
```

## 🎯 Game Rules

1. Player chooses Rock, Paper, or Scissors
2. Computer makes its choice
3. Winner is determined by game logic
4. Score is updated
5. Continue for multiple rounds

### Win Conditions

| Your Choice | Beats | Loses To |
|------------|-------|----------|
| Rock 🪨 | Scissors | Paper |
| Paper 📄 | Rock | Scissors |
| Scissors ✂️ | Paper | Rock |

## ⚙️ Configuration

Edit `config.py`:

```python
CHOICES = ['rock', 'paper', 'scissors']

RULES = {
    'rock': 'scissors',      # Rock beats Scissors
    'paper': 'rock',         # Paper beats Rock
    'scissors': 'paper'      # Scissors beats Paper
}

DIFFICULTY = 'medium'        # easy, medium, hard

SYMBOLS = {
    'rock': '🪨',
    'paper': '📄',
    'scissors': '✂️'
}
```

## 🎯 Difficulty Levels

### Easy Mode
- Computer plays randomly
- No strategy
- Fair game of chance
- Good for beginners

### Medium Mode
- Computer occasionally responds strategically
- Uses basic pattern recognition
- Balanced gameplay

### Hard Mode
- Computer analyzes player patterns
- Predicts likely next move
- Challenging to beat
- Great for advanced players

## 📊 Score Tracking

The game tracks:
- **Wins** - Number of rounds won
- **Losses** - Number of rounds lost
- **Ties** - Number of tied rounds
- **Win Percentage** - Percentage of wins
- **Current Streak** - Consecutive wins/losses

## 💡 Game Strategies

### For Players

1. **Random Strategy** - Mix up choices randomly
2. **Pattern Breaking** - Don't repeat the same choice
3. **Psychology** - Try to predict opponent's move
4. **Statistical** - Play statistically balanced choices

### AI Strategies (Implemented)

1. **Easy AI** - Pure random selection
2. **Medium AI** - Counter last choice occasionally
3. **Hard AI** - Track patterns and predict

## 🧪 Testing

### Run Tests

```bash
pytest test_game.py -v
```

### Test Coverage

- Win/loss/tie detection
- Score calculation
- AI behavior
- Input validation
- Game flow

## 📈 Gameplay Analytics

The game provides:
- Round-by-round results
- Cumulative statistics
- Win/loss ratios
- Performance metrics
- Streak information

## 🎨 Customization

### Add New Choices

Modify `config.py` to extend game:

```python
CHOICES = ['rock', 'paper', 'scissors', 'lizard', 'spock']
```

### Custom Messages

Edit game strings for personalization

### Sound Effects (GUI)

Add sound for wins/losses

## 📦 Dependencies

Minimal dependencies for CLI version!

Optional for enhanced features:
```
pytest>=6.0.0
```

## 🚀 Future Enhancements

- [ ] Multiplayer mode (PvP)
- [ ] Leaderboard system
- [ ] Extended rules (Rock-Paper-Scissors-Lizard-Spock)
- [ ] Sound effects
- [ ] GUI with animations
- [ ] Online multiplayer
- [ ] Achievement system
- [ ] Tournament mode

## 🎓 Learning Outcomes

This project demonstrates:
- Game logic implementation
- Random number generation
- Control flow
- Score tracking
- User input handling
- AI/Computer logic
- Testing practices

## 🤝 Contributing

Contributions welcome! Ideas:
- Better AI algorithms
- GUI improvements
- Additional game modes
- Performance optimizations
- Bug fixes

## 🐛 Troubleshooting

### Invalid input error
- Use lowercase: 'rock', 'paper', 'scissors'
- No spaces before/after choice

### Score not tracking
- Check variables are initialized
- Verify game flow logic

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💼 Author

**Furqan Ahmed**
- GitHub: [@Furqan-Ahmed2006](https://github.com/Furqan-Ahmed2006)
- LinkedIn: [Furqan Ahmed](https://www.linkedin.com/in/furqanahmedcs)

## 🎮 Related Games

- Number Guessing Game
- Tic Tac Toe Game
- Snake Water Gun Game

---

**Last Updated**: June 2026  
**Status**: Active & Maintained ✅
