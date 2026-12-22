# 📦 Install

This page is written for the agent that installs the rules. A person can follow it too.

You need Claude Code with its `claude` command, and `curl`.

---

## Install

Run this in a terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/jinhuang712/i-am-overwhelmed/master/install-claude.sh | sh
```

[`install-claude.sh`](install-claude.sh) adds the marketplace and installs the plugin. Then it checks that the plugin is installed and enabled, and prints its version. It runs these two commands, which you can also run yourself:

```bash
claude plugin marketplace add jinhuang712/i-am-overwhelmed
claude plugin install i-am-overwhelmed@i-am-overwhelmed
```

Then tell the user to restart Claude Code. The output style turns on by itself.

⚠️ It replaces any output style the user picked, such as Explanatory, because Claude Code allows one at a time.

To check that it worked, now or later, run:

```bash
curl -fsSL https://raw.githubusercontent.com/jinhuang712/i-am-overwhelmed/master/install-claude.sh | sh -s -- --check
```

---

## Update

Run the install line again: when the marketplace and the plugin are already there, the script updates them.

---

## Remove

Go back to the output style you had with:

```bash
claude plugin disable i-am-overwhelmed@i-am-overwhelmed
```
