# Each elective has an interest tag and a set of required skills.
courses = {
    "Machine Learning": ("AI", {"Python", "Statistics"}),
    "Computer Vision": ("AI", {"Python", "Linear Algebra"}),
    "Data Analytics": ("Data", {"SQL"}),
    "Web Design": ("Web", {"HTML"})
}


def advise(interests, skills):
    matches = []
    for name, (tag, required) in courses.items():
        if tag in interests and required <= skills:
            matches.append(name)
    return matches


interests = {"AI", "Data"}
skills = {"Python", "Statistics", "SQL"}
print("Recommended electives")
for course in advise(interests, skills):
    print("-", course)
