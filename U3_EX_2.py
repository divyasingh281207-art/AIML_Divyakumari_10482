def recommend(interests, skills):
    courses = {
        "Artificial Intelligence": ({"ai", "robotics", "data"}, {"python", "math"}),
        "Cyber Security": ({"security", "networking"}, {"networking", "programming"}),
        "Web Development": ({"web", "design"}, {"html", "css", "javascript"}),
        "Data Science": ({"data", "statistics", "ai"}, {"python", "math", "statistics"}),
    }
    scores = {}
    for course, (wanted, required) in courses.items():
        scores[course] = len(interests & wanted) + len(skills & required)
    for course, score in sorted(scores.items(), key=lambda item: item[1], reverse=True):
        print(f"{course}: match score {score}")
    best = max(scores, key=scores.get)
    print("\nRecommended elective:", best)

if __name__ == "__main__":
    interests = set(input("Enter interests (comma separated): ").lower().replace(" ", "").split(","))
    skills = set(input("Enter skills (comma separated): ").lower().replace(" ", "").split(","))
    recommend(interests, skills)
