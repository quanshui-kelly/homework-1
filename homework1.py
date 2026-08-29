import numpy
import nltk

############################################################
# CIS 521: Homework 1
############################################################

student_name = "Xinyuan Quan"

# This is where your grade report will be sent.
student_email = "quanshui@seas.upenn.edu"

############################################################
# Section 1: Python Concepts
############################################################

python_concepts_question_1 = """
Python is strongly typed: 
operations between incompatible types raise an error.
Example: '1' + 1 raises TypeError.

Python is dynamically typed: 
variables are not bound to a fixed type; they can reference objects of any type at runtime.
Example: x = 5 (int); later x = "hello" (str) is valid.
"""

python_concepts_question_2 = """
The problem is that lists are mutable and unhashable, so they cannot be used as dictionary keys.
Solution: use tuples, because tuples are immutable and hashable.
eg: points_to_names = {(0, 0): "home", (1, 2): "school", (-1, 1): "market"}
"""

python_concepts_question_3 = """
concatenate2 is much faster for large inputs.
Reason: concatenate1 uses += in a loop, which creates a new string object at each iteration.
The join() method first calculates the total length, allocates memory once, and copies all characters.
"""

############################################################
# Section 2: Working with Lists
############################################################


def extract_and_apply(lst, p, f):
    return [f(x) for x in lst if p(x)]


def concatenate(seqs):
    return [i for seq in seqs for i in seq]


def transpose(matrix):
    return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]


############################################################
# Section 3: Sequence Slicing
############################################################


def copy(seq):
    return seq[:]


def all_but_last(seq):
    return seq[:-1]


def every_other(seq):
    return seq[::2]


############################################################
# Section 4: Combinatorial Algorithms
############################################################


def prefixes(seq):
    for i in range(len(seq) + 1):
        yield seq[:i]


def suffixes(seq):
    for i in range(len(seq) + 1):
        yield seq[i:]


def slices(seq):
    for i in range(len(seq)):
        for j in range(i + 1, len(seq) + 1):
            yield seq[i:j]


############################################################
# Section 5: Text Processing
############################################################


def normalize(text):
    return " ".join(text.lower().split())


def no_vowels(text):
    return "".join(char for char in text if char.lower() not in "aeiou")


def digits_to_words(text):
    dictionary = {
        "0": "zero",
        "1": "one",
        "2": "two",
        "3": "three",
        "4": "four",
        "5": "five",
        "6": "six",
        "7": "seven",
        "8": "eight",
        "9": "nine",
    }
    words = [dictionary[char] for char in text if char.isdigit()]
    return " ".join(words)


def to_mixed_case(name):
    list = name.split("_")
    list = [part for part in list if part]

    if len(list) == 0:
        return ""

    result = list[0].lower()

    for part in list[1:]:
        result += part.capitalize()

    return result


############################################################
# Section 6: Polynomials
############################################################


class Polynomial(object):

    def __init__(self, polynomial):
        self.polynomial = tuple(polynomial)

    def get_polynomial(self):
        return self.polynomial

    def __neg__(self):
        result = []
        for a, b in self.polynomial:
            result.append((-a, b))
        return Polynomial(result)

    def __add__(self, other):
        return Polynomial(self.polynomial + other.polynomial)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        result = []

        for a, b in self.polynomial:
            for c, d in other.polynomial:
                coefficient = a * c
                power = b + d
                result.append((coefficient, power))

        return Polynomial(result)

    def __call__(self, x):
        total = 0

        for coefficient, power in self.polynomial:
            total += coefficient * (x**power)

        return total

    def simplify(self):
        dict = {}

        for coefficient, power in self.polynomial:
            if power in dict:
                dict[power] += coefficient
            else:
                dict[power] = coefficient

        result = []

        for power, coefficient in dict.items():
            if coefficient != 0:
                result.append((coefficient, power))

        result.sort(reverse=True, key=lambda item: item[1])

        if len(result) == 0:
            result = [(0, 0)]

        self.polynomial = tuple(result)

    def __str__(self):
        list = []

        for coefficient, power in self.polynomial:
            # first, work with the power
            if power == 0:
                term = str(abs(coefficient))

            elif power == 1:
                if abs(coefficient) == 1:
                    term = "x"
                else:
                    term = str(abs(coefficient)) + "x"

            else:
                if abs(coefficient) == 1:
                    term = "x^" + str(power)
                else:
                    term = str(abs(coefficient)) + "x^" + str(power)
            # then, work with the coefficient
            if coefficient < 0:
                sign = "-"
            else:
                sign = "+"

            list.append((sign, term))

        result = ""

        for i, (sign, term) in enumerate(list):
            if i == 0:
                if sign == "-":
                    result += "-" + term
                else:
                    result += term
            else:
                result += " " + sign + " " + term

        return result


############################################################
# Section 7: Python Packages
############################################################

import numpy as np


def sort_array(list_of_matrices):
    arrays = []

    for matrix in list_of_matrices:
        flat_one = matrix.flatten()
        arrays.append(flat_one)

    result = np.concatenate(arrays)

    result = np.sort(result)[::-1]

    return result.astype(int)


import nltk

nltk.download("stopwords")
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger")
nltk.download("averaged_perceptron_tagger_eng")


def POS_tag(sentence):

    sentence = sentence.lower()
    tokens = nltk.word_tokenize(sentence)
    stop_words = nltk.corpus.stopwords.words("english")

    words = []
    for word in tokens:
        if word not in stop_words and word.isalpha():
            words.append(word)

    return nltk.pos_tag(words)


############################################################
# Section 8: Feedback
############################################################


# Just an approximation is fine.
feedback_question_1 = """
5
"""

feedback_question_2 = """
Many questions require handling of many edge cases
"""

feedback_question_3 = """
The problems are very comprehensive and based on basic understanding. All is good.
"""
