"""Fake stack of the second repo (IDP-73 iteration 6). No cloud resources.

- note       -> update in place
- petLength  -> replace of RandomPet
- baseStack  -> another repo's stack in the same environment, read through a
                StackReference (the backend is the environment's, so this works across repos)
"""
import pulumi
import pulumi_random as random
from pulumi_command import local

cfg = pulumi.Config()
pet = random.RandomPet("pet", prefix=cfg.require("team"), length=cfg.get_int("petLength") or 2)
note = cfg.get("note") or "hello"
local.Command("note", create=f"echo note: {note}")

base_name = pulumi.StackReference(cfg.require("baseStack")).require_output("name")

pulumi.export("name", pet.id)
pulumi.export("sandboxBaseName", base_name)
