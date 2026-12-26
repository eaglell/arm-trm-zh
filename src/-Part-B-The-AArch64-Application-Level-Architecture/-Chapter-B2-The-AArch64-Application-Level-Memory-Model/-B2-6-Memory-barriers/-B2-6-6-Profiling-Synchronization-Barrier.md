##### ​B2.6.6 Profiling Synchronization
Barrier

##### B2.6.6 Profiling Synchronization Barrier

The `PSB` instruction is a barrier that ensures that all existing profiling data for the current PE has been formatted, and profiling buffer addresses have been translated such that all writes to the profiling buffer have been initiated. A following `DSB` instruction completes when the writes to the profiling buffer have completed.

If the Statistical Profiling Extension is not implemented, this instruction executes as a `NOP`.
