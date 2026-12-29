def reply(message):
    return f"you said: {message}"

def main():
    print("Nori is ready, Type 'quit' to stop.")
    while True:
        message = input("You: ")
        if message == "quiz":
            break
        print("Nori", reply(message))

if __name__=="__main__":
    main()