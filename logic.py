from random import randint
import requests
from datetime import datetime,timedelta


class Pokemon:
    pokemons = {}
    def __init__(self, pokemon_trainer):
        """
        Инициализация объекта (конструктор)
        """
        self.pokemon_trainer = pokemon_trainer   
        self.last_feed_time = datetime.now()
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.hp = randint(1,500)
        self.power = randint(1,400)
        Pokemon.pokemons[pokemon_trainer] = self


    def get_img(self):
        """
        Метод для получения картинки покемона через API
        """
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['home']['front_shiny'])
        else:
            return "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/home/shiny/12.png"


    def attack(self, enemy):
        """
        Метод для реализации атаки между покемонами
        """
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}! "


    def get_name(self):
        """
        Метод для получения имени покемона через API
        """
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    def info(self):
        """
        Метод класса для получения информации
        """
        return f"Имя твоего покемона: {self.name},Здоровье твое покемона {self.hp},Сила твоего покемона {self.power}"


    def show_img(self):
        """
        Метод класса для получения картинки покемона
        """
        return self.img

    
    def feed(self, feed_interval = 20, hp_increase = 10 ):
        """
        Метод для кормления покемона
        """
        current_time = datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time+delta_time}"

        
class Wizard(Pokemon):
    def __init__(self, pokemon_trainer):
        """
        Инициализация объекта (конструктор)
        """
        super().__init__(pokemon_trainer)
        self.hp += 50


    def feed(self):
        """
        Метод для кормления покемона
        """
        return super().feed(hp_increase=15)

    
    def info(self):
        """
        Метод класса для получения информации
        """
        return "У тебя покемон волшебник "+super().info()

    
class Fighter(Pokemon):
    def __init__(self, pokemon_trainer):
        """
        Инициализация объекта (конструктор)
        """
        super().__init__(pokemon_trainer)
        self.power += 10


    def attack(self, enemy):
        """
        Метод атаки
        """
        super_power = randint(5,15)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return result + f"\nБоец применил супер-атаку силой:{super_power} "

    
    def info(self):
        """
        Метод класса для получения информации
        """
        return "У тебя покемон боец "+super().info()

    
    def feed(self):
        """
        Метод для кормления покемона
        """
        return super().feed(feed_interval=15)

    
if __name__ == "__main__":
    pokemon = Pokemon("username1")
    print(pokemon.info())
    fighter = Fighter("username2")
    print(pokemon.attack(fighter))
    print(pokemon.feed())
    print(fighter.feed())
    wizard = Wizard("username3")
    print(wizard.feed())
    print(wizard.info())
    print(fighter.info())