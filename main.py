import requests

def get_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    try:
        response = requests.get(url)
        data = response.json()
        return f"Joke: {data['setup']}\nPunchline: {data['punchline']}\n"
    except Exception as e:
        return "Sorry, couldn't fetch a joke at the moment.\n"

def get_trivia():
    url = "http://numbersapi.com/random/trivia"
    try:
        response = requests.get(url)
        return f"Trivia: {response.text}\n"
    except Exception as e:
        return "Sorry, couldn't fetch trivia right now.\n"

def get_fun_fact():
    url = "https://uselessfacts.jsph.pl/random.json?language=en"
    try:
        response = requests.get(url)
        data = response.json()
        return f"Fun Fact: {data['text']}\n"
    except Exception as e:
        return "Sorry, couldn't fetch a fun fact now.\n"

def main():
    print("Welcome! Get your daily dose of fun with our Fun Facts & Jokes Fetcher.\n")
    while True:
        print("Select one:")
        print("1. Joke")
        print("2. Trivia")
        print("3. Fun Fact")
        print("4. Exit")
        choice = input("Type your choice (1/2/3/4): ").strip()
        if choice == "1":
            print(get_joke())
        elif choice == "2":
            print(get_trivia())
        elif choice == "3":
            print(get_fun_fact())
        elif choice == "4":
            print("Goodbye! Have a great day.")
            break
        else:
            print("Invalid choice, please try again.\n")

if __name__ == "__main__":
    main()
