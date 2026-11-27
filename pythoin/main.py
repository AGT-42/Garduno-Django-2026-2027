names = ["Ana", "Ben", "Cara", "Dan","Ella"]
scores = [[85,90, 78], [60,55,70],[92,88,95],[45,50,40],[75,80,70],]
exam_scores = [88, 58, 94, 50, 72]

#Weights: 0.40 quiz weight and 0.60 exam weight = 60 passing

quiz_weight=0.4
exam_weight=0.6 

def compute_quiz_average(scores):
    total = 0
    for scores in scores:
        total += scores
        
    return 0

# def compute_final_grades(names, quizzes, exams):  
#     results = []
#     for name, quiz_scores, exam_score in zip(names, quizzes, exams):
#         quiz_avg = compute_quiz_average(quiz_scores)
#         final = (quiz_avg * quiz_weight) + (exam_score * exam_weight)
#         passing = (final>60)
#         results.append({
#             "name": name,
#             "quiz_avg": round(quiz_avg, 2),
#             "exam": exam_score,
#             "final": round(final, 2),
#             "passing": (passing)
#         })
    # return results

# def print_rankings(results):
#rank w sort
    
    
# def find_at_risk(results, passing):
#final = (quiz_avg * quiz_weight) + (exam_score * exam_weight)
#
#     failed = (final<60)
#     return failed
#bagsak & malapit bumagsak
#         

    
# def check_class_status(results, passing):
#fail
# def main():
#     if name == "main": main()
