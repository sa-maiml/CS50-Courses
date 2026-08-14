import csv
import itertools
import sys

PROBS = {

    # Unconditional probabilities for having gene
    "gene": {
        2: 0.01,
        1: 0.03,
        0: 0.96
    },

    "trait": {

        # Probability of trait given two copies of gene
        2: {
            True: 0.65,
            False: 0.35
        },

        # Probability of trait given one copy of gene
        1: {
            True: 0.56,
            False: 0.44
        },

        # Probability of trait given no gene
        0: {
            True: 0.01,
            False: 0.99
        }
    },

    # Mutation probability
    "mutation": 0.01
}


def main():

    # Check for proper usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")
    people = load_data(sys.argv[1])

    # Keep track of gene and trait probabilities for each person
    probabilities = {
        person: {
            "gene": {
                2: 0,
                1: 0,
                0: 0
            },
            "trait": {
                True: 0,
                False: 0
            }
        }
        for person in people
    }

    # Loop over all sets of people who might have the trait
    names = set(people)
    for have_trait in powerset(names):

        # Check if current set of people violates known information
        fails_evidence = any(
            (people[person]["trait"] is not None and
             people[person]["trait"] != (person in have_trait))
            for person in names
        )
        if fails_evidence:
            continue

        # Loop over all sets of people who might have the gene
        for one_gene in powerset(names):
            for two_genes in powerset(names - one_gene):

                # Update probabilities with new joint probability
                p = joint_probability(people, one_gene, two_genes, have_trait)
                update(probabilities, one_gene, two_genes, have_trait, p)

    # Ensure probabilities sum to 1
    normalize(probabilities)

    # Print results
    for person in people:
        print(f"{person}:")
        for field in probabilities[person]:
            print(f"  {field.capitalize()}:")
            for value in probabilities[person][field]:
                p = probabilities[person][field][value]
                print(f"    {value}: {p:.4f}")


def load_data(filename):
    """
    Load gene and trait data from a file into a dictionary.
    File assumed to be a CSV containing fields name, mother, father, trait.
    mother, father must both be blank, or both be valid names in the CSV.
    trait should be 0 or 1 if trait is known, blank otherwise.
    """
    data = dict()
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            data[name] = {
                "name": name,
                "mother": row["mother"] or None,
                "father": row["father"] or None,
                "trait": (True if row["trait"] == "1" else
                          False if row["trait"] == "0" else None)
            }
    return data


def powerset(s):
    """
    Return a list of all possible subsets of set s.
    """
    s = list(s)
    return [
        set(s) for s in itertools.chain.from_iterable(
            itertools.combinations(s, r) for r in range(len(s) + 1)
        )
    ]


def joint_probability(people, one_gene, two_genes, have_trait):
    """
    Compute and return a joint probability.
    """
    joint_p = 1.0

    for person in people:
        # Determine gene count for this person
        if person in two_genes:
            genes = 2
        elif person in one_gene:
            genes = 1
        else:
            genes = 0

        # Determine trait status for this person
        trait = person in have_trait

        mother = people[person]["mother"]
        father = people[person]["father"]

        # Case 1: No parents listed in data -> Use unconditional probability
        if mother is None and father is None:
            gene_p = PROBS["gene"][genes]

        # Case 2: Parents are listed -> Calculate inheritance probabilities
        else:
            # Calculate probability of passing gene for each parent
            parent_prob = {}
            for parent in [mother, father]:
                if parent in two_genes:
                    parent_prob[parent] = 1 - PROBS["mutation"]
                elif parent in one_gene:
                    parent_prob[parent] = 0.5
                else:
                    parent_prob[parent] = PROBS["mutation"]

            m_prob = parent_prob[mother]
            f_prob = parent_prob[father]

            # Calculate probability of child getting target gene count
            if genes == 2:
                # Gets gene from both parents
                gene_p = m_prob * f_prob
            elif genes == 1:
                # Gets gene from mother ONLY or father ONLY
                gene_p = (m_prob * (1 - f_prob)) + ((1 - m_prob) * f_prob)
            else:  # genes == 0
                # Gets gene from neither parent
                gene_p = (1 - m_prob) * (1 - f_prob)

        # Probability of having (or not having) trait given gene count
        trait_p = PROBS["trait"][genes][trait]

        # Combine into total joint probability
        joint_p *= gene_p * trait_p

    return joint_p


def update(probabilities, one_gene, two_genes, have_trait, p):
    """
    Add to `probabilities` a new joint probability `p`.
    Each person should have their "gene" and "trait" distributions updated.
    """
    for person in probabilities:
        # Determine person's gene count for this joint probability scenario
        if person in two_genes:
            genes = 2
        elif person in one_gene:
            genes = 1
        else:
            genes = 0

        # Determine person's trait status
        trait = person in have_trait

        # Add joint probability to corresponding running totals
        probabilities[person]["gene"][genes] += p
        probabilities[person]["trait"][trait] += p


def normalize(probabilities):
    """
    Update `probabilities` such that each probability distribution
    is normalized (i.e., sums to 1, with relative proportions the same).
    """
    for person in probabilities:
        # Normalize gene distribution
        total_gene_p = sum(probabilities[person]["gene"].values())
        if total_gene_p > 0:
            for g in probabilities[person]["gene"]:
                probabilities[person]["gene"][g] /= total_gene_p

        # Normalize trait distribution
        total_trait_p = sum(probabilities[person]["trait"].values())
        if total_trait_p > 0:
            for t in probabilities[person]["trait"]:
                probabilities[person]["trait"][t] /= total_trait_p


if __name__ == "__main__":
    main()
