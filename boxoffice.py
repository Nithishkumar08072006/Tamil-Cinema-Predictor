def predict_box_office():
    print("--- 🎬 Tamil Cinema Box Office Predictor ---")
    movie_name = input("Movie Name: ")
    hero = input("Hero (e.g., Vijay, Ajith, Suriya, Others): ").lower()
    director = input("Director (e.g., Lokesh, Nelson, Shankar, Others): ").lower()
    music = input("Music Director (e.g., Anirudh, ARR, Others): ").lower()

    score = 0

    if hero in ['vijay', 'ajith', 'rajini', 'kamal']:
        score += 40
    elif hero in ['suriya', 'vikram', 'sivakarthikeyan', 'dhanush']:
        score += 30
    else:
        score += 15

    if director in ['lokesh', 'nelson', 'atlee', 'shankar']:
        score += 30
    elif director in ['vetrimaran', 'mari selvaraj', 'sudha kongara']:
        score += 25
    else:
        score += 10

    if music in ['anirudh', 'ar rahman']:
        score += 20
    elif music in ['yuvan', 'santhosh narayanan', 'gvp']:
        score += 15
    else:
        score += 5

    buzz = int(input("Teaser/Trailer Buzz (Rate 1 to 10): "))
    score += (buzz * 1)

    print(f"\nFinal Success Score for {movie_name}: {score}/100")
    
    if score >= 85:
        result = "🔥 INDUSTRY HIT / BLOCKBUSTER!"
    elif score >= 65:
        result = "✅ CLEAN HIT"
    elif score >= 45:
        result = "✨ AVERAGE / ABOVE AVERAGE"
    else:
        result = "❌ BELOW AVERAGE / FLOP"

    print(f"Prediction: {result}")

predict_box_office()