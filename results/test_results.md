# Test results

LLM: `hf.co/bartowski/Qwen2.5-7B-Instruct-GGUF:Q4_K_M` | Embeddings: `sentence-transformers/all-MiniLM-L6-v2` | Threshold: 0.25

**Passed 9/10**

Checks are automatic keyword checks. Read every answer and correct the verdicts by hand.

## 1. What is the minimum attendance required to write the exam?

- Answer: Students must have at least 75 percent attendance in each course to sit for the end semester examination.
- Retrieved: academic_regulations.pdf, page 1 (0.67), academic_regulations.pdf, page 2 (0.56), library_and_fees.txt (0.38)
- Correct file retrieved: True
- Verdict: PASS

## 2. What is the fee for revaluation of one paper?

- Answer: Rs. 400 per paper.
- Retrieved: academic_regulations.pdf, page 2 (0.48), library_and_fees.txt (0.40), academic_regulations.pdf, page 1 (0.25)
- Correct file retrieved: True
- Verdict: PASS

## 3. By what time must hostel students return?

- Answer: Hostel residents must return by 9:30 PM on all days.
- Retrieved: hostel_rules.docx (0.79), library_and_fees.txt (0.37), academic_regulations.pdf, page 1 (0.33)
- Correct file retrieved: True
- Verdict: PASS

## 4. How many books can an undergraduate borrow?

- Answer: Undergraduate students may borrow 4 books.
- Retrieved: library_and_fees.txt (0.59), academic_regulations.pdf, page 2 (0.34), academic_regulations.pdf, page 1 (0.27)
- Correct file retrieved: True
- Verdict: PASS

## 5. What is the maximum late fee for tuition?

- Answer: The maximum late fee for tuition is Rs. 3000.
- Retrieved: library_and_fees.txt (0.60), academic_regulations.pdf, page 1 (0.47), academic_regulations.pdf, page 2 (0.44)
- Correct file retrieved: True
- Verdict: PASS

## 6. I have 70% attendance because I was ill. What can I do?

- Answer: You may apply for condonation on medical grounds. You need a medical certificate and a fee of Rs. 500.
- Retrieved: academic_regulations.pdf, page 1 (0.45), library_and_fees.txt (0.20), hostel_rules.docx (0.19)
- Correct file retrieved: True
- Verdict: PASS

## 7. Can I keep a kettle in my room?

- Answer: I could not find this in the documents.
- Retrieved: hostel_rules.docx (0.20), academic_regulations.pdf, page 1 (0.10), academic_regulations.pdf, page 2 (0.04)
- Correct file retrieved: True
- Verdict: FAIL

## 8. What is the placement record of the college?

- Answer: I could not find this in the documents.
- Retrieved: academic_regulations.pdf, page 1 (0.39), academic_regulations.pdf, page 2 (0.37), library_and_fees.txt (0.16)
- Correct file retrieved: n/a
- Verdict: PASS

## 9. How much is the hostel fee per year?

- Answer: I could not find this in the documents.
- Retrieved: hostel_rules.docx (0.38), library_and_fees.txt (0.31), academic_regulations.pdf, page 1 (0.27)
- Correct file retrieved: n/a
- Verdict: PASS

## 10. Who won the 2011 Cricket World Cup?

- Answer: I could not find this in the documents.
- Retrieved: academic_regulations.pdf, page 2 (0.14), academic_regulations.pdf, page 1 (0.07), library_and_fees.txt (0.05)
- Correct file retrieved: n/a
- Verdict: PASS
