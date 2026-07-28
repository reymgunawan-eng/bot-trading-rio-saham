"""
scanner/candidate.py

Generate pivot candidates.
"""

from scanner.pivot import Pivot


class Candidate:

    @staticmethod
    def hlh(pivots):
        """
        HIGH - LOW - HIGH
        """

        result = []

        for i in range(len(pivots) - 2):

            a = pivots[i]
            b = pivots[i + 1]
            c = pivots[i + 2]

            if (
                a["type"] == "HIGH"
                and b["type"] == "LOW"
                and c["type"] == "HIGH"
            ):

                result.append(
                    {
                        "type": "HLH",
                        "points": [a, b, c],
                    }
                )

        return result

    @staticmethod
    def lhl(pivots):
        """
        LOW - HIGH - LOW
        """

        result = []

        for i in range(len(pivots) - 2):

            a = pivots[i]
            b = pivots[i + 1]
            c = pivots[i + 2]

            if (
                a["type"] == "LOW"
                and b["type"] == "HIGH"
                and c["type"] == "LOW"
            ):

                result.append(
                    {
                        "type": "LHL",
                        "points": [a, b, c],
                    }
                )

        return result

    @staticmethod
    def hlhlh(pivots):
        """
        HIGH LOW HIGH LOW HIGH
        """

        result = []

        for i in range(len(pivots) - 4):

            p = pivots[i:i + 5]

            types = [
                x["type"]
                for x in p
            ]

            if types == [
                "HIGH",
                "LOW",
                "HIGH",
                "LOW",
                "HIGH",
            ]:

                result.append(
                    {
                        "type": "HLHLH",
                        "points": p,
                    }
                )

        return result

    @staticmethod
    def lhlhl(pivots):
        """
        LOW HIGH LOW HIGH LOW
        """

        result = []

        for i in range(len(pivots) - 4):

            p = pivots[i:i + 5]

            types = [
                x["type"]
                for x in p
            ]

            if types == [
                "LOW",
                "HIGH",
                "LOW",
                "HIGH",
                "LOW",
            ]:

                result.append(
                    {
                        "type": "LHLHL",
                        "points": p,
                    }
                )

        return result