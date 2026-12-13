# [Silver I] Ubiquitous Religions - 1778 

[문제 링크](https://acmicpc.net/problem/1778) 

### 성능 요약

메모리: 100064 KB, 시간: 316 ms, 언어: PyPy3

### 분류

자료 구조, 분리 집합, 플러드 필, 그래프, 그래프 탐색

### 제출 일자

2026년 12월 13일 11:21:22

### 문제 설명

<p>There are so many different religions in the world today that it is difficult to keep track of them all. You are interested in finding out how many different religions students in your university believe in.</p>

<p>You know that there are n students in your university (0&nbsp;&lt;&nbsp;<em>n</em>&nbsp;≤&nbsp;50000). It is infeasible for you to ask every student their religious beliefs. Furthermore, many students are not comfortable expressing their beliefs. One way to avoid these problems is to ask&nbsp;<em>m</em>&nbsp;(0&nbsp;≤&nbsp;<em>m</em>&nbsp;≤&nbsp;&nbsp;<em>n</em>(<em>n</em>-1)/2) pairs of students and ask them whether they believe in the same religion (e.g. they may know if they both attend the same church). From this data, you may not know what each person believes in, but you can get an idea of the upper bound of how many different religions can be possibly represented on campus. You may assume that each student subscribes to at most one religion.</p>

### 입력 

 <p>The input consists of a number of cases. Each case starts with a line specifying the integers&nbsp;<em>n</em>&nbsp;and&nbsp;<em>m</em>. The next&nbsp;<em>m</em>&nbsp;lines each consists of two integers i and j, specifying that students i and j believe in the same religion. The students are numbered 1 to&nbsp;<em>n</em>. The end of input is specified by a line in which&nbsp;<em>n</em>&nbsp;=&nbsp;<em>m</em>&nbsp;= 0.</p>

### 출력 

 <p>For each test case, print on a single line the case number (starting with 1) followed by the maximum number of different religions that the students in the university believe in.</p>

