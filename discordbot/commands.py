from discord import app_commands

from scanner.engine import Engine
from scanner.report import Report


def setup_commands(bot):

    @bot.event
    async def on_ready():

        await bot.tree.sync()

        print("--------------------------------")

        print("Discord Bot Ready")

        print(bot.user)

        print("--------------------------------")

    #
    # /scan
    #

    @bot.tree.command(
        name="scan",
        description="Scan stock pattern"
    )

    @app_commands.describe(

        symbol="Example : ANTM"

    )

    async def scan(

        interaction,

        symbol: str

    ):

        await interaction.response.defer()

        symbol = symbol.upper()

        if not symbol.endswith(".JK"):

            symbol += ".JK"

        results = Engine.scan_symbol(symbol)

        if len(results) == 0:

            await interaction.followup.send(

                f"No pattern found for {symbol}"

            )

            return

        messages = []

        for result in results:

            if result.status.lower() == "breakout":

                messages.append(

                    Report.breakout(result)

                )

            else:

                messages.append(

                    Report.forming(result)

                )

        await interaction.followup.send(

            "\n\n--------------------------------------\n\n".join(messages)

        )


@bot.tree.command(
    name="breakout",
    description="Scan breakout pattern"
)

async def breakout(interaction):

    await interaction.response.defer()

    messages = []

    with open("symbols.csv") as f:

        for line in f:

            symbol = line.strip()

            if symbol == "":
                continue

            results = Engine.scan_symbol(symbol)

            for result in results:

                if result.status.lower() != "breakout":
                    continue

                messages.append(

                    Report.breakout(result)

                )

    if len(messages) == 0:

        await interaction.followup.send(

            "No breakout found."

        )

        return

    await interaction.followup.send(

        "\n\n--------------------------------------------\n\n".join(messages)

    )

@bot.tree.command(
    name="forming",
    description="Scan forming pattern"
)

async def forming(interaction):

    await interaction.response.defer()

    messages = []

    with open("symbols.csv") as f:

        for line in f:

            symbol = line.strip()

            if symbol == "":
                continue

            results = Engine.scan_symbol(symbol)

            for result in results:

                if result.status.lower() != "forming":
                    continue

                messages.append(

                    Report.forming(result)

                )

    if len(messages) == 0:

        await interaction.followup.send(

            "No forming pattern."

        )

        return

    await interaction.followup.send(

        "\n\n--------------------------------------------\n\n".join(messages)

    )

@bot.tree.command(
    name="weekly",
    description="Weekly scan"
)

@app_commands.describe(
    symbol="Example : ANTM"
)

async def weekly(

    interaction,

    symbol: str

):

    await interaction.response.defer()

    if not symbol.endswith(".JK"):

        symbol += ".JK"

    results = Engine.scan_symbol(

        symbol,

        timeframe="1wk"

    )

    if len(results) == 0:

        await interaction.followup.send(

            "No pattern."

        )

        return

    text = []

    for r in results:

        if r.status.lower() == "breakout":

            text.append(

                Report.breakout(r)

            )

        else:

            text.append(

                Report.forming(r)

            )

    await interaction.followup.send(

        "\n\n".join(text)

    )


@bot.tree.command(
    name="monthly",
    description="Monthly scan"
)

@app_commands.describe(
    symbol="Example : ANTM"
)

async def monthly(

    interaction,

    symbol: str

):

    await interaction.response.defer()

    if not symbol.endswith(".JK"):

        symbol += ".JK"

    results = Engine.scan_symbol(

        symbol,

        timeframe="1mo"

    )

    if len(results) == 0:

        await interaction.followup.send(

            "No pattern."

        )

        return

    text = []

    for r in results:

        if r.status.lower() == "breakout":

            text.append(

                Report.breakout(r)

            )

        else:

            text.append(

                Report.forming(r)

            )

    await interaction.followup.send(

        "\n\n".join(text)

    )

message = []

for r in results:

    if r.status.lower() == "breakout":

        message.append(
            Report.breakout(r)
        )

    else:

        message.append(
            Report.forming(r)
        )

await interaction.followup.send(

    Report.separator().join(message)

)