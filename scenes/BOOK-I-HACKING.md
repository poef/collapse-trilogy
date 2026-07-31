
# Provisional scene: cleaning the boxes

**Status:** PROVISIONAL  
**Book:** I  
**Period:** university years, likely 1992–1994  
**Location:** student residence or informal real-life meeting  
**Dominant mode:** technical suspense, camaraderie, casual criminality

## Purpose

- Move from harmless pattern play into real power and moral consequence.
- Show an underground hacker group that normally meets through IRC but sometimes gathers in person.
- Establish maintenance of compromised systems as ordinary work.
- Demonstrate the protagonist spotting structural duplication in a security patch.
- Show that both hackers first interpret a serious global vulnerability through the effect
  on their own access.
- Prepare the later transition from hacking to weak-signal collection and market systems.

## Group

The autobiographical group name **Timewasters** should probably be fictionalized if real
people or crimes remain recognizable.

Members are geographically distributed and meet through IRC. Some know each other in person.

Period language should avoid **pwned**. Depending on voice, use:

- owned;
- rooted;
- our boxes;
- boxen;
- machines we had;
- simply the hostnames.

## Friend's activity

The friend is “cleaning up” a large set of compromised servers, including systems at CERN.

Routine work includes:

- removing or reducing traces in login and system logs;
- managing packet-sniffer and keylogger output;
- preventing capture files from filling disks;
- checking tripwires and unexpected changes;
- defending access from other intruders;
- monitoring administrator activity;
- maintaining stolen accounts and passwords.

The moral tone should remain casual. He treats other people's systems as infrastructure that
requires upkeep.

## CERT alert

The hackers are surreptitiously following mail received by the Dutch computer emergency
response team. One member has failed to remove or secure messages promptly enough, allowing
continued access.

A new advisory from Sun reports an urgent vulnerability affecting SunOS on SPARC systems.

## Fictionalized vulnerability

Use an authentic-feeling but fictional flaw:

- older SPARC systems emulate certain multiply and divide operations through privileged
  kernel trap handlers;
- a crafted register state or operand causes memory corruption in the multiply-emulation path;
- successful exploitation yields kernel/root privilege;
- Sun distributes an emergency patch for the multiply handler.

Avoid claims of access “above the kernel” or patching CPU bytecode.

## Action

1. The alert arrives.
2. Both hackers realize large parts of their compromised infrastructure may be patched.
3. They rapidly inspect host versions and patch status.
4. They use stolen access to Sun internal systems, forums, or source material.
5. They examine the patch and compare the multiply and divide paths.
6. The protagonist notices the same structural flaw remains in the divide handler.
7. Relief: they do not yet need to replace the exploit across all their systems.

Possible compressed exchange:

> They fixed multiply.  
> And divide?  
> Scroll. Search. Same structure.  
> No.

Do not over-explain the exploit in dialogue. The urgency and recognition matter more than
precise assembly.

## Character role

The friend is operationally skilled: persistence, cleaning, defence, and access management.

The protagonist notices the repeated structure. This echoes the maze:

- defenders close one local route;
- he recognizes the equivalent route that remains;
- exact machine state matters less than the duplicated pattern.

## Moral role

The scene should not condemn them from outside. Let the reader enjoy their competence and
then notice what they fail to consider.

Their first relief is not that systems are now safer. It is that the divide path still lets
them keep control.

## Research / fictionalization

- Final hostnames, group name, CERT details, and exploit mechanics should remain fictionalized.
- Period atmosphere, system administration, IRC culture, logs, sniffers, and Sun/SPARC
  terminology should feel authentic.
