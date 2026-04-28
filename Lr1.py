

import time
import Levenshtein
from fuzzywuzzy import fuzz


#  обычный левенштейн
def levenshtein(s1, s2):
    n = len(s1)
    m = len(s2)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # первая строка и столбец
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j

    # считаем матрицу
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if s1[i - 1] == s2[j - 1] else 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,        # удаление
                dp[i][j - 1] + 1,        # вставка
                dp[i - 1][j - 1] + cost  # замена
            )

    return dp[n][m]


#  дамерау-левенштейн
def damerau_levenshtein(s1, s2):
    n = len(s1)
    m = len(s2)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j

    for i in range(1, n + 1):
        for j in range(1, m + 1):

            cost = 0 if s1[i - 1] == s2[j - 1] else 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

            # транспозиция
            if i > 1 and j > 1 and \
               s1[i - 1] == s2[j - 2] and \
               s1[i - 2] == s2[j - 1]:

                dp[i][j] = min(dp[i][j], dp[i - 2][j - 2] + 1)

    return dp[n][m]


# сравнение всех методов
def compare(text1, text2):

    start = time.time()
    my_lev = levenshtein(text1, text2)
    t1 = time.time() - start

    start = time.time()
    my_dam = damerau_levenshtein(text1, text2)
    t2 = time.time() - start

    start = time.time()
    lib_lev = Levenshtein.distance(text1, text2)
    t3 = time.time() - start

    start = time.time()
    fuzzy = fuzz.ratio(text1, text2)
    t4 = time.time() - start

    print("Мой Левенштейн:", my_lev, "время:", t1)
    print("Мой Дамерау:", my_dam, "время:", t2)
    print("Lib Levenshtein:", lib_lev, "время:", t3)
    print("FuzzyWuzzy (%):", fuzzy, "время:", t4)


# запуск
if __name__ == "__main__":

    print('введите текст 1')
    text1 = input()
    print('введите текст 2')
    text2 = input()


    compare(text1, text2)
