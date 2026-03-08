# Function to calculate PageRank
def pagerank(graph, iterations=10, d=0.85):

    # Get all pages from the graph dictionary
    pages = list(graph.keys())
    print(graph.keys())   # print page names

    # Total number of pages
    N = len(pages)

    # Initialize PageRank of every page = 1
    pr = {page: 1 for page in pages}

    # Run PageRank calculation for given number of iterations
    for i in range(iterations):

        # Dictionary to store new PageRank values
        new_pr = {}

        # Calculate PageRank for each page
        for page in pages:

            # This stores the sum of rank contributions from incoming links
            rank_sum = 0

            # Check every node to see if it links to the current page
            for node in pages:

                # If current page is in the outgoing links of node
                if page in graph[node]:

                    # Add contribution of that node
                    # Contribution = PageRank of node / number of outgoing links of node
                    rank_sum += pr[node] / len(graph[node])

            # Apply PageRank formula
            new_pr[page] = (1 - d) + d * rank_sum

        # Update PageRank values for next iteration
        pr = new_pr

        # Print PageRank values after each iteration
        print(f"\nIteration {i+1}")
        for page in pr:
            print(f"{page}: {round(pr[page],4)}")

    
    return pr


# -------- USER INPUT GRAPH --------

# Graph representation
# Each page points to the pages in the list
graph = {
    "A": ["B", "C"],   # A links to B and C
    "B": ["C"],        # B links to C
    "C": ["A","D"],    # C links to A and D
    "D": ["C","B"]     # D links to C and B
}


iterations = 5


pagerank(graph, iterations)