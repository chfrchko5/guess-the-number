from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.containers import Vertical
from textual.widgets import Button, Static, Input
from textual.validation import Number
import random

intro_tcss = 'css/intro.tcss'
difficulty_tcss = 'css/difficulty.tcss'
guessing_tcss = 'css/guessing.tcss'

random_number = random.randrange(1, 100)

class IntroScreen(Screen):
    CSS_PATH = intro_tcss

    def compose(self) -> ComposeResult:
        yield Vertical(
            Static("Welcome to the Number Guessing Game", classes='header'),
            Static("Press continue to enter difficulty selection for the game"),
            Button("Continue", id="continue")
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "continue":
            self.app.push_screen(DifficultyScreen())

class DifficultyScreen(Screen):
    CSS_PATH = difficulty_tcss

    def compose(self) -> ComposeResult:
        yield Vertical(
                Static("Please select one of the difficulties to play the game"),
                Static('The higher the difficulty the less chances you have to guess the number'),
                Static("Select game difficulty", classes="header"),
                Button("Easy", id="easy"),
                Button("Medium", id="medium"),
                Button("Hard", id="hard")
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id in ['easy', 'medium', 'hard']:
            difficulty_map = {
                'easy': 10,
                'medium': 5,
                'hard': 3
            }
            chances = difficulty_map[event.button.id]
            self.app.notify(f"You have selected '{event.button.label}' difficulty")
            self.app.push_screen(GuessingScreen(chances=chances, label=event.button.label))

class GuessingScreen(Screen):
    CSS_PATH = guessing_tcss
    
    def __init__(self, chances: int, label):
        super().__init__()
        self.chances = chances
        self.difficulty = label
        self.random_number = random.randint(1, 100)
        self.tries = 0

    def compose(self) -> ComposeResult:
        yield Static(f"Your selected difficulty is {self.difficulty} with {self.chances} chances to guess")
        yield Static("Im thinking of a number between 1 and 100...")
        yield Input(placeholder='Your guess', type='integer', max_length=3, validators=[(Number(minimum=1, maximum=100))])

    def on_input_submitted(self, event: Input.Submitted) -> None:
        user_number = int(event.value)
        self.tries += 1

        if user_number == self.random_number:
            self.app.notify('congrats')
            return
        # add a screen to show win + quit or play again
        if self.tries >= self.chances:
            self.app.notify('loser')
            return
        # add a screen to show lose + quit or play again
        if user_number > self.random_number:
            self.app.notify("LOWER")
        else:
            self.app.notify("HIGHER")

        event.input.value = ""    

class GuessNumber(App):
    def on_mount(self):
        self.push_screen(IntroScreen())

if __name__ == "__main__":
    app = GuessNumber()
    app.run()