# Reporting a security problem

Stronger Timber runs code that a model wrote, on your own computer. While a tool is being checked, its limits are supposed
to hold, so a way around them is serious, and we want to know.

**Please report it privately.** On this repository's page on GitHub, open the **Security** tab and choose **Report a
vulnerability**. Only the maintainers can see what you write there. Please don't open a public issue before there is a fix.

Tell us what you did, what happened, and which Linux and bubblewrap version you have. If an AI tool helped you to find it
or to write the report, say so, and please check that the problem is real first.

This project is looked after in its maintainers' spare time. You will get an answer as soon as somebody has read it, and
credit for the find if you'd like it.

## What counts

- A tool that changes a file or goes online while `./check` runs it, although its `limits.toml` doesn't allow that.
- Code in this repository that does something harmful, or something that its purpose doesn't mention.

## What doesn't

- **A tool reading your files.** The limits stop it from changing files and going online, not from reading.
- **What a check does.** The checks start test programs and measure them, so they run without limits.
- **A tool that you run yourself.** The limits only hold while it is checked.
- **Anything done with `--no-limits`.** It switches the limits off, and says so.

For all four, the advice is the same: read a tool and its checks before you run them.
