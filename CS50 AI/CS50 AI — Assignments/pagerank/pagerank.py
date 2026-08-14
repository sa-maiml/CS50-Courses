import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    probabilities = {}
    total_pages = len(corpus)
    links = corpus[page]

    # If the page has no outgoing links, treat it as having links to all pages (including itself)
    if not links:
        for p in corpus:
            probabilities[p] = 1 / total_pages
        return probabilities

    # Base probability for choosing any page at random
    random_prob = (1 - damping_factor) / total_pages

    # Probability for choosing a page via an outgoing link
    link_prob = damping_factor / len(links)

    for p in corpus:
        probabilities[p] = random_prob
        if p in links:
            probabilities[p] += link_prob

    return probabilities


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    counts = {page: 0 for page in corpus}

    # First sample is chosen uniformly at random
    current_page = random.choice(list(corpus.keys()))
    counts[current_page] += 1

    # Remaining n - 1 samples using the transition model
    for _ in range(n - 1):
        probabilities = transition_model(corpus, current_page, damping_factor)
        pages = list(probabilities.keys())
        weights = list(probabilities.values())

        # Pick next page based on weights
        current_page = random.choices(pages, weights=weights, k=1)[0]
        counts[current_page] += 1

    # Convert counts to proportions (PageRank values)
    pagerank = {page: count / n for page, count in counts.items()}
    return pagerank


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    N = len(corpus)
    # Start with an equal rank for every page
    pagerank = {page: 1 / N for page in corpus}

    while True:
        new_pagerank = {}
        max_change = 0

        for page in corpus:
            # Random surfer term: (1 - d) / N
            rank = (1 - damping_factor) / N

            # Sum up contributions from all pages `i` that link to `page`
            link_sum = 0
            for i in corpus:
                # If page `i` has no links, it effectively links to all pages
                if not corpus[i]:
                    link_sum += pagerank[i] / N
                elif page in corpus[i]:
                    link_sum += pagerank[i] / len(corpus[i])

            rank += damping_factor * link_sum
            new_pagerank[page] = rank

        # Check convergence (if no rank changes by more than 0.001)
        for page in corpus:
            change = abs(new_pagerank[page] - pagerank[page])
            if change > max_change:
                max_change = change

        pagerank = new_pagerank

        if max_change < 0.001:
            break

    return pagerank


if __name__ == "__main__":
    main()
