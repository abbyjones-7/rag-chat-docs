from search import search
TEST_SET = [
    ("what is the professors name?", 1),
    ("when are office hours?", 1),
    ("what are the course prerequisites?", 1),
    ("do I need any materials for this course?", 2),
    ("what are the main topics covered in this course?", 2),
    ("what type of assignments will I have?", 3),
    ("what is the grading scale?", 7 ),
    ("what is the late policy?", 5),
    ("what is the AI policy?", 6),
    ("what is the teaching philosophy?", 4)
]

def run_eval(k):
    counter = 0
    hits = 0
    for question, correct_page in TEST_SET:
        results = search(question, k)
        pages = [meta["page"] for _, meta in results]
        hit = correct_page in pages
        if hit:
            hits += 1
            status = "HIT "
        else: status = "MISS"
        print(f"{status} | {question} | expected p{correct_page}, got {pages}")
    rate = hits/len(TEST_SET)
    print(f"\nHit Rate @{k}: {hits}/{len(TEST_SET)} ({rate:.0%})\n")

if __name__ == "__main__":
    run_eval(3)
    run_eval(5)