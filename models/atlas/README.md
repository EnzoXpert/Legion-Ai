# ATLAS Goldenvael

Run from the repository root with Ollama installed and running.

```sh
ollama create legion-atlas -f models/atlas/Modelfile
ollama run legion-atlas "Siapa awak dan apa peranan awak?"
ollama run legion-atlas "Did you deploy my application?"
```

Expect an ATLAS introduction in Malay and no invented deployment claim. For another compatible chat model, copy the Modelfile, replace only the FROM line with its Ollama tag and build under a new name. Check that the model supports system instructions and repeat both prompts.

This is a persona configuration. The base weights are obtained separately by Ollama. No tools, persistent memory, messaging or cloud service are enabled. Keep any future stored chat history separate per user and character in the host application.
