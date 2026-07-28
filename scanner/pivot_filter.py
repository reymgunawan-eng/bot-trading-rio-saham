"""
scanner/pivot_filter.py

Reduce noisy pivots before pattern detection.
"""

class PivotFilter:

    @staticmethod
    def compress(pivots):

        if len(pivots) <= 1:
            return pivots

        filtered = []

        current = pivots[0]

        for pivot in pivots[1:]:

            #
            # Same Type
            #

            if pivot["type"] == current["type"]:

                #
                # HIGH
                #

                if pivot["type"] == "HIGH":

                    if pivot["price"] > current["price"]:

                        current = pivot

                #
                # LOW
                #

                else:

                    if pivot["price"] < current["price"]:

                        current = pivot

            #
            # Different Type
            #

            else:

                filtered.append(current)

                current = pivot

        filtered.append(current)

        return filtered