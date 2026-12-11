#!/usr/bin/env python3
"""Generalize + tidy the ME452 public copy for a public GitHub release.

Rules applied uniformly across all .md files:
  1. Personal references (Prof. Bhalla, Andrew, SDSU, section/date, ErrorLog markers)
     -> generalized or removed, keeping the surrounding teaching content.
  2. User-specific source/build references (paths, filenames, TeachPackets, session
     records, personal solvers) -> stripped or generalized.
  3. Exam-specifics (midterm names/scores/Q-numbers) -> generalized.
  4. Slide-deck filenames -> generic "the Module N slides" (no redundant "slides").
  5. Formatting tidy: trailing whitespace, excess blank lines, consistent spacing.

Run on the public copy (me452-public/), not the originals.
"""
import re, os, glob, sys

ROOT = "/mnt/network_drive/obsidian/me452-public"

def transform(text):
    # ---------- Personal references ----------
    # Professor name -> generic role
    text = text.replace("Prof. Bhalla", "the professor")
    text = text.replace("Bhalla", "the instructor")
    # "Bhalla's" / "Bhalla said" are covered by the "Bhalla" substring above.

    # Personal name / institution / section -> generalize or remove
    text = re.sub(r"\bof Andrew's\b", "", text)          # "a logged slip of Andrew's" -> drop possessive
    text = re.sub(r"\bfor Andrew\b", "", text)           # "compiled for Andrew" -> drop
    text = re.sub(r"\bAndrew\b", "", text)               # any remaining bare "Andrew"
    text = text.replace("/mnt/myshare/", "")              # personal path prefix -> strip
    text = re.sub(r"\bsdsu2026\b", "", text)             # year-tagged directory -> generic
    text = text.replace("SDSU", "")                      # institution -> generic
    text = text.replace("ME 452-5PM", "")                # section time -> remove
    text = re.sub(r"\b5PM\b", "", text)                  # fallback for bare "5PM"
    text = re.sub(r"\bFall 2026\b", "", text)            # semester -> generic

    # ---------- Dates / session refs -> generalize ----------
    text = text.replace("the 2026-09-23 lecture recording", "the lecture recording")
    text = text.replace("2026-09-23", "")
    text = text.replace("2026-12-01", "")
    text = text.replace("9/23 lecture", "the lecture")
    text = text.replace("on 9/23", "in lecture")
    text = text.replace("in the 9/23 lecture", "in the lecture")
    text = text.replace("the 9/23 lecture", "the lecture")
    text = text.replace("+ 9/23 lecture", "")            # drop session date from deck refs
    text = text.replace("11/17 practice", "a practice session")
    text = text.replace("10/23", "")                     # fin-session date -> drop
    # generic fallback for any remaining bare "9/23"
    text = re.sub(r"\b9/23\b", "", text)

    # ---------- ErrorLog markers -> remove (keep surrounding advice) ----------
    # 1) Parentheticals: strip the whole "(ErrorLog ...)" regardless of what is
    #    inside it (#N), ";", ":" or trailing words.  Non-greedy up to first ")".
    text = re.sub(r"\(ErrorLog[^)]*\)", "", text)
    # 2) Inline references that are NOT inside parentheses -> generalize.
    text = text.replace("the one ErrorLog #45 got wrong", "a logged boundary-condition case")
    text = text.replace("Getting those signs wrong is ErrorLog #5", "Getting those signs wrong is a common error")
    text = text.replace("ErrorLog #44: ", "")              # 7.6 case: drop the marker, keep the explanation
    text = re.sub(r"ErrorLog #[0-9]+", "", text)          # any remaining inline "#N"
    # 3) The personal log file itself -> gone
    text = text.replace("`ErrorLog.md`", "")
    text = text.replace("ErrorLog.md", "")
    # 4) "#1–#45" / "every mistake #1–#45" -> generalize
    text = re.sub(r"every mistake #[0-9]+–#[0-9]+", "the accumulated mistakes", text)
    text = re.sub(r"#1–#45", "", text)

    # ---------- Midterm specifics -> generic ----------
    text = text.replace("Midterm 1", "the first midterm")
    text = text.replace("Midterm 2", "the second midterm")
    text = text.replace("Midterm-1", "the first midterm")
    text = text.replace("Midterm-2", "the second midterm")
    # drop specific question counts / scores
    text = re.sub(r"\(4 questions, symbolic\)", "(symbolic questions)", text)
    text = re.sub(r"\(30/20/30/20, one light numeric\)", "", text)
    text = re.sub(r"\(100/100, 10/28\)", "", text)
    text = re.sub(r"\(11/18\)", "", text)
    text = re.sub(r"\(100/100\)", "", text)
    text = re.sub(r"\(10/28\)", "", text)
    # Q-numbering -> generic
    text = re.sub(r"Midterm 1 Q[0-9]", "a question from the first midterm", text)
    text = re.sub(r"Midterm 2 Q[0-9]", "a question from the second midterm", text)
    # standalone Q references (e.g. "**Q4**", "Q3(a)") -> drop the number, keep the rest
    text = re.sub(r"\*\*Q[0-9]\*\*", "", text)
    text = re.sub(r"Q[0-9]\(a\)", "", text)
    text = re.sub(r"Q[0-9]\b", "", text)

    # ---------- User-specific source/build refs -> strip ----------
    text = text.replace("master_doc_parts/", "")         # build-path prefix -> generic
    text = text.replace("TeachPackets/", "")             # packet-path prefix -> generic
    text = text.replace("ME452_Portable", "")            # portable-dir -> generic
    text = text.replace("Class notes Module 5.pdf", "class notes")
    text = text.replace("Fall2026_ME_452 -5PM_Heat Transfer.pdf", "the course syllabus")
    text = text.replace("GMT20260923-234550_Recording.transcript.vtt", "the lecture recording")
    text = text.replace("MasterDoc_Session_2026-12-01.md", "the session record")
    text = text.replace("FundamentalsofHeatandMassTransfer- 8 EDITION.pdf", "")
    text = text.replace("ME452_Master_Lectures.md", "the master lecture document")  # personal master file -> generic
    # personal exam / practice / study files -> generalize
    text = text.replace("Midterm1/midterm1.pdf", "the first midterm")
    text = text.replace("midterm2.pdf", "the second midterm")
    text = re.sub(r"IMG_564[0-9]*\.HEIC", "", text)
    # midterm score references -> remove
    text = re.sub(r"MT1 100/100", "", text)
    text = re.sub(r"MT2 11/18", "", text)
    text = text.replace("Me452 Midterm Review.pdf", "the midterm review")
    text = text.replace("MidTerm1PracticeProblems.pdf", "the first-midterm practice")
    text = text.replace("Midterm2practicesolution.pdf", "the second-midterm practice")
    text = text.replace("PracticeProblemsMidterm2.pptx", "the second-midterm practice")
    text = text.replace("Me452 Homework 1.pdf", "the first homework")
    text = text.replace("HW2ME452.pdf", "the second homework")
    text = text.replace("Midterm1_Assist.md", "the midterm assistance")
    text = text.replace("Module6_ReviewPlan.md", "the Module 6 review plan")
    text = text.replace("ME452_StudyPlan.md", "the study plan")
    # personal solvers / session records -> generalize (targeted, no risky regexes)
    text = text.replace("Module*_Session_*.md", "the session records")
    text = text.replace("heat_transfer_sec5pm.m", "the in-class MATLAB code")
    text = text.replace("cfd_1.xlsx", "the finite-difference solver")
    text = text.replace("cfd_2.xlsx", "the finite-difference solver")
    text = text.replace("flow_1.xlsx", "the flow solver")
    text = text.replace("flow_2.xlsx", "the flow solver")
    text = text.replace("Flow1_Key.md", "")
    text = text.replace("Flow2_Spec.md", "")
    text = text.replace("Flow2_Key.md", "")
    text = text.replace("M5_fd_ghost_generic.m", "the finite-difference solver code")
    text = text.replace("M5_fd_ghost.cpp", "")
    text = text.replace("M5_fd_ghost", "")
    text = text.replace("cpp/", "")

    # ---------- Slide-deck refs -> generic (avoid redundant "slides"/"slide") ----------
    # First handle the "slide(s)"-attached patterns so we don't double the word.
    text = text.replace("Module4.pdf/.ppt", "the Module 4 slides")
    text = text.replace("Module3.ppt", "the Module 3 slides")
    text = text.replace("Module3-Part2.ppt", "the Module 3 slides")
    # regex: "ModuleN.pdf slide(s)" -> "the Module N slide(s)"  (keeps the number/part)
    text = re.sub(r"Module(\d+)\.pdf (slides?|slide)\b", r"the Module \1 \2", text)
    # general fallback for remaining bare "ModuleN.pdf" -> "the Module N slides"
    text = re.sub(r"Module(\d+)\.pdf\b", r"the Module \1 slides", text)
    # bare "slide N" / "slides N" without a deck name stay generic (already fine)

    # ---------- Formatting tidy ----------
    text = re.sub(r"[ \t]+\n", "\n", text)               # trailing whitespace -> strip
    text = re.sub(r"\n{3,}", "\n\n", text)               # 3+ blank lines -> 2
    return text

def main():
    files = glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
    changed = 0
    for f in files:
        with open(f, "r", encoding="utf-8") as fh:
            orig = fh.read()
        new = transform(orig)
        if new != orig:
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(new)
            changed += 1
    print(f"Processed {len(files)} files, {changed} changed.")

if __name__ == "__main__":
    main()