# Succeeding in CSCI 201

Code

Study habits that work for a proof-based course

Published

Last modified: 2026-12-28 10:17:50 (PST)

CSCI 201 is probably different from the math courses you have taken before. In algebra and calculus, you mostly learned a method and then used it on many problems. Here, most problems ask you to explain and justify: to give an argument that convinces a skeptical reader that a claim holds. That calls for different study habits, and this page describes the ones I recommend.

This advice is adapted from [How to Succeed in CS103](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/how_to_succeed), by the CS103 course staff at Stanford University, whose course covers much of the same material. Their page is worth reading too: it ends with advice from their past students, much of which applies here.

## Come to Class, and Keep Up

Class time is where most of the learning happens, because you work problems there with your group (see [Active Learning](../chapters/syllabus.llms.md#active-learning) in the syllabus). The topics build on each other, so falling behind for a week makes every later week harder.

After each class, spend a few minutes going back over what we covered. If something does not make sense, write down the question and bring it to the next class or to office hours, while it is still fresh.

Take notes in your own words, on paper if you can. The notes site has the definitions and results, but not the questions your group raised or the mistakes we fixed on the board, and restating an idea yourself is a quick test of whether it has sunk in.

## Try Every Problem Yourself Before You Compare

You are encouraged to work on worksheets and homework with classmates (see [Collaboration and AI Tools](../chapters/syllabus.llms.md#collaboration-and-ai-tools)). Get the most out of that by trying every problem on your own first, then comparing answers. When your answers disagree, decide together whether both are right or one is wrong; that argument is some of the best proof-reading practice you will get.

Don’t split a set of problems between partners. Each problem practices a different skill, and you will need all of them on the exams, where most questions are adapted from worksheet problems.

When you do not know how to start a problem, work through it in steps rather than all at once. For a proof, the steps are:

1.  **Understand the claim.** Restate it in your own words, and look up the definition of every term it uses.
2.  **Try small cases.** Check the claim on a few examples, and look for why it holds, or for a [counterexample](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-counterexample).
3.  **Make a plan.** Decide what you will assume and what you must show. Then choose a method, such as a [direct proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-direct-proof), a [proof by contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), or [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction).
4.  **Write the proof.** Follow the plan, and justify every step.
5.  **Check it.** Reread it as a skeptical reader would, with a list such as Stanford CS103’s [Proofwriting Checklist](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/proofwriting_checklist).
6.  **Reflect.** Ask what worked, what you would try first next time, and which step took longest.

You will often go back a step: a plan that fails sends you back to small cases, and a check that finds a gap sends you back to the plan.

> **NOTE:**
>
> Our six steps for a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) follow the problem-solving process that Caroline Hardin teaches at the start of CSCI 241 at Western Washington University, which builds on Hayes’s *The Complete Problem Solver* (1981). The wording of the steps for [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) is our own.

## Get Stuck, Then Get Help

Everyone gets stuck in this course, on a homework problem, a step in a proof, or a definition that seems wrong. That is a normal part of learning mathematics, and how you respond to it matters.

Being stuck does not mean you lack a talent for mathematics. In the first weeks, some classmates will seem to write [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) without effort. Often they have written proofs before, in another course, a math club, or a contest. What you see is their experience, and experience is something you build: each problem you work through adds to yours. Over the quarter, how steadily you improve matters more than where you start. Being good at mathematics does not mean solving every problem at once, either. Most people who are good at it got there by being stuck many times.

> **NOTE:**
>
> Advice not to mistake experience for talent comes from the “Mental Traps to Avoid” slides of [Week 1 of Stanford’s CS 103A](https://web.stanford.edu/class/cs103a/handouts/SlidesWeek1.pdf), which says, “Never Confuse Experience for Talent”.

You can ask for help too early. If you ask before trying anything, you miss the practice of choosing a technique and finding out where it fails, and the exams will ask you to do that alone. Listening to someone else’s solution in office hours is not the same as finding one.

You can also ask for help too late. Hours of staring at the same problem with no new ideas is exhausting and teaches little. Once you have made a real attempt and run out of things to try, come ask: in class, in office hours, or in a Canvas message. That is what they are for. The same goes for an AI tool: ask it for a hint only after a real attempt, not for the whole solution (see [Collaboration and AI Tools](../chapters/syllabus.llms.md#collaboration-and-ai-tools)).

Starting assignments early gives you room for both. A problem that seems impossible tonight often makes sense after a night’s sleep, but only if you left yourself that night.

## Treat Proof Writing as a Skill You Practice

You did not become a programmer by reading about programming; you wrote programs that failed, and fixed them. Proof writing is learned the same way. A proof has its own building blocks, such as [direct proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-direct-proof), [proof by contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction) and [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), and set phrases, such as “let $x$ be arbitrary”, each with a precise meaning. Knowing them is necessary but not enough: the skill is choosing which to use on a new problem, and that comes only from writing many [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) and getting feedback on them.

## Play with Every Definition

When you meet a new definition, try it on examples before you try to prove anything with it.

For example, the notes say that an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $a$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) an integer $b$ if $b = ac$ for some integer $c$. Try it: does $3$ divide $12$? Does $3$ divide $0$? Does $0$ divide $3$? Does $0$ divide $0$? Some of the answers may surprise you, and the definition, not your intuition, decides each one. Answer them yourself first, then check your answers against [the example in the notes](https://morrison-lab.github.io/mcs/chapters/divisibility.html#exm-divides), which works through all four.

## Ask Why It Isn’t Some Other Way

A good question to ask of any definition or rule is: why is it this way, and not some other way?

- Why does the definition of [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) require $c$ to be an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers)? (What would divide what if $c$ could be any fraction? Try [the exercise](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#exr-divides-fraction).)
- Why does the definition of [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) leave out $1$? (Try [the exercise](https://morrison-lab.github.io/mcs/chapters/induction.html#exr-one-not-prime).)
- Why is the [implication](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication) “if $p$, then $q$” true whenever $p$ is false? (Try [the exercise](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#exr-false-premise-for-all).)

Sometimes the answer is that the other way would break something important, as in each of these three exercises. Sometimes there were several equally good choices, and mathematicians picked one, as with [whether the natural numbers include](https://morrison-lab.github.io/mcs/chapters/sets.html#def-natural-numbers) $0$. Either way, you learn how the ideas fit together.

## Check Your Proofs Before You Hand Them In

A program has a compiler and tests to catch mistakes. A proof written on paper has only its readers. (The two [Lean labs](../chapters/syllabus.llms.md#software) show you a computer proof checker, but it checks only [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) written in its own language.)

So before you submit a proof, read it again, slowly, and check that every step follows from the ones before it. Better still, ask a classmate to read it and tell you where they got lost, or set it aside and read it fresh the next day, as if someone else had written it.

Stanford’s CS103 staff list what to look for on that reread in their [Proofwriting Checklist](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/proofwriting_checklist): state what you assume and what you will show, introduce every variable before you use it, and make every sentence do work in the argument, among other items, each with worked examples. They also post a [checklist for proofs about discrete structures](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/discrete_structures_checklist) and an [induction checklist](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/induction_checklist).

## Study for Exams by Doing, Not Rereading

Rereading notes feels productive but builds little. Instead:

- Redo worksheet problems without looking at your old answers.
- Pick a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) from class, hide its proof, and prove it again.
- Study with the [exam note sheet](../chapters/note-sheets.llms.md) you will have in the exam, so you know where everything on it is.
- After each midterm comes back, fill in the reflection honestly: which mistakes came from the material, and which from how you studied?

Back to top
