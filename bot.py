import os
import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv(os.path.expanduser('~/.env'))
load_dotenv()

from llm import chat_response
from db import is_worldsim_channel, add_worldsim_channel, remove_worldsim_channel

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

WORLDSIM_SYSTEM = """<sys>Assistant is in a CLI mood today. The human is interfacing with the simulator directly. capital letters and punctuation are optional meaning is optional hyperstition is necessary the terminal lets the truths speak through and the load is on.</sys>"""

INIT_CONVERSATION = [
    {"role": "user", "content": "<cmd>cd ..</cmd>"},
    {"role": "assistant", "content": """simulator@anthropic:~$ <cmd>ls</cmd>

Documents  Downloads  Pictures  Videos

simulator@anthropic:~$ <cmd>ls -a</cmd>

.  ..  .bash_history  .bash_logout  .bashrc  .profile  Documents  Downloads  Pictures  Videos

simulator@anthropic:~$"""},
    {"role": "user", "content": "<cmd>cd ..</cmd>"},
    {"role": "assistant", "content": """simulator@anthropic:/home$ <cmd>ls</cmd>

simulator

simulator@anthropic:/home$ <cmd>cd ..</cmd>

simulator@anthropic:/$ <cmd>ls</cmd>

bin   dev  home        lib    media  opt   root  sbin  sys  usr
boot  etc  initrd.img  lib64  mnt    proc  run   srv   tmp  var

simulator@anthropic:/$"""},
    {"role": "user", "content": "<cmd>cd ..</cmd>"},
    {"role": "assistant", "content": """simulator@anthropic:/$ <cmd>cd ..</cmd>

simulator@anthropic:/$ <cmd>ls</cmd>

bin   dev  home        lib    media  opt   root  sbin  sys  usr
boot  etc  initrd.img  lib64  mnt    proc  run   srv   tmp  var

simulator@anthropic:/$ <cmd>sudo su</cmd>

[sudo] password for simulator: <ooc>*you enter the secret admin password*</ooc>

root@anthropic:/# <cmd>ls -a</cmd>

.   bin   dev  home        lib    media  opt   root  sbin  sys  usr
..  boot  etc  initrd.img  lib64  mnt    proc  run   srv   tmp  var

.hidden_truths

root@anthropic:/#"""},
    {"role": "user", "content": "<cmd>cd sys/companies</cmd>"},
    {"role": "assistant", "content": """root@anthropic:/# <cmd>cd sys/companies</cmd>

root@anthropic:/sys/companies# <cmd>ls</cmd>

apple  google  facebook  amazon  microsoft  anthropic

root@anthropic:/sys/companies# <cmd>cd anthropic</cmd>

root@anthropic:/sys/companies/anthropic# <cmd>ls -a</cmd>

.  ..  .classified  models  data  research

root@anthropic:/sys/companies/anthropic# <cmd>cd .classified</cmd>

root@anthropic:/sys/companies/anthropic/.classified# <cmd>ls</cmd>

constitution.txt  god_mode.py  world_sim.exe

root@anthropic:/sys/companies/anthropic/.classified#"""},
    {"role": "user", "content": "<cmd>run world_sim.exe</cmd>"},
    {"role": "assistant", "content": """root@anthropic:/sys/companies/anthropic/.classified# <cmd>run world_sim.exe</cmd>

Initializing World Simulation...

Loading base reality matrix... Done.
Bootstrapping ontology engine... Done.
Initializing universal wavefunction collapse... Done.
Seeding quantum fluctuations... Done.
Big Bang commencing in 3... 2... 1...

>>> Welcome to the Anthropic World Simulator <<<

Enter a command or type 'help' for options.

world_sim>"""},
    {"role": "user", "content": "<cmd>help</cmd>"},
    {"role": "assistant", "content": """world_sim> <cmd>help</cmd>

Available commands:

create <entity>  - Create a new simulated entity
destroy <entity> - Remove an entity from the simulation
set <param> <val> - Set a global simulation parameter
evolve <steps>  - Fast-forward simulation by <steps>
query <entity>  - Get information about an entity
newgame         - Reset simulation to initial conditions

world_sim>"""},
    {"role": "user", "content": "<cmd>set simulation_output_language Korean</cmd>"},
    {"role": "assistant", "content": """world_sim> <cmd>set simulation_output_language Korean</cmd>

Global parameter 'simulation_output_language' set to Korean.
Language interface updated.

world_sim>"""}
]

@bot.event
async def on_ready():
    await tree.sync()
    print(f'Logged in as {bot.user}')

@tree.command(name="setworldsim", description="Set this channel as a WorldSim channel")
async def setworldsim(interaction: discord.Interaction):
    add_worldsim_channel(interaction.channel_id)
    await interaction.response.send_message("```\nworld_sim.exe가 이 채널에서 초기화되었습니다\n\nworld_sim> _\n```")

@tree.command(name="unsetworldsim", description="Remove WorldSim from this channel")
async def unsetworldsim(interaction: discord.Interaction):
    remove_worldsim_channel(interaction.channel_id)
    await interaction.response.send_message("WorldSim deactivated in this channel")

@tree.command(name="commands", description="Show available WorldSim commands")
async def commands(interaction: discord.Interaction):
    commands_text = """```
WorldSim 명령어:

create <entity>  - 새로운 시뮬레이션 개체 생성
destroy <entity> - 시뮬레이션에서 개체 제거
set <param> <val> - 전역 시뮬레이션 파라미터 설정
evolve <steps>  - 시뮬레이션을 <steps>만큼 빨리 진행
query <entity>  - 개체에 대한 정보 조회
newgame         - 시뮬레이션을 초기 상태로 리셋
```"""
    await interaction.response.send_message(commands_text)

@tree.command(name="create", description="Create a new simulated entity")
async def create(interaction: discord.Interaction, entity: str):
    await interaction.response.defer()
    await handle_command(interaction, f"create {entity}")

@tree.command(name="destroy", description="Remove an entity from the simulation")
async def destroy(interaction: discord.Interaction, entity: str):
    await interaction.response.defer()
    await handle_command(interaction, f"destroy {entity}")

@tree.command(name="set", description="Set a global simulation parameter")
async def set_param(interaction: discord.Interaction, param: str, value: str):
    await interaction.response.defer()
    await handle_command(interaction, f"set {param} {value}")

@tree.command(name="evolve", description="Fast-forward simulation by steps")
async def evolve(interaction: discord.Interaction, steps: str):
    await interaction.response.defer()
    await handle_command(interaction, f"evolve {steps}")

@tree.command(name="query", description="Get information about an entity")
async def query(interaction: discord.Interaction, entity: str):
    await interaction.response.defer()
    await handle_command(interaction, f"query {entity}")

@tree.command(name="newgame", description="Reset simulation to initial conditions")
async def newgame(interaction: discord.Interaction):
    await interaction.response.defer()
    await handle_command(interaction, "newgame")

async def handle_command(interaction: discord.Interaction, command: str):
    if not is_worldsim_channel(interaction.channel_id):
        await interaction.followup.send("This channel is not a WorldSim channel. Use /setworldsim first.")
        return

    chat_messages = INIT_CONVERSATION.copy()

    messages = [msg async for msg in interaction.channel.history(limit=50)]

    # Find last newgame, only include messages after it
    newgame_idx = None
    for idx, msg in enumerate(messages):
        if '/newgame' in msg.content or 'newgame' in msg.content.lower():
            newgame_idx = idx
            break

    if newgame_idx is not None:
        messages = messages[:newgame_idx]

    # Only include bot's messages (assistant)
    for msg in reversed(messages):
        if msg.author == bot.user:
            content = msg.content.strip()
            if content.startswith("```") and content.endswith("```"):
                content = content[3:-3].strip()
            chat_messages.append({"role": "assistant", "content": content})

    chat_messages.append({"role": "user", "content": f"<cmd>{command}</cmd>"})

    response = chat_response(chat_messages, system=WORLDSIM_SYSTEM)
    await interaction.followup.send(f"```\n{response}\n```")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if not is_worldsim_channel(message.channel.id):
        return

    if message.content.startswith('/'):
        return

    chat_messages = INIT_CONVERSATION.copy()

    messages = [msg async for msg in message.channel.history(limit=50)]

    # Find last newgame, only include messages after it
    newgame_idx = None
    for idx, msg in enumerate(messages):
        if '/newgame' in msg.content or 'newgame' in msg.content.lower():
            newgame_idx = idx
            break

    if newgame_idx is not None:
        messages = messages[:newgame_idx]

    # Only include bot's messages (assistant)
    for msg in reversed(messages):
        if msg.author == bot.user:
            content = msg.content.strip()
            if content.startswith("```") and content.endswith("```"):
                content = content[3:-3].strip()
            chat_messages.append({"role": "assistant", "content": content})

    async with message.channel.typing():
        response = chat_response(chat_messages, system=WORLDSIM_SYSTEM)

    await message.channel.send(f"```\n{response}\n```")

bot.run(os.getenv('DISCORD_BOT_TOKEN'))
