##### ​J1.4.627 Hint_SharedUpdate

##### J1.4.627 Hint_SharedUpdate

<div>

    // Hint_SharedUpdate()
    // ===================
    // Provides a hint to the memory system that if the next instruction in program order generates an
    // Explicit Memory Effect, then it is to a location that one or more other threads of execution
    // are likely to subsequently update, and there is a performance benefit to ensuring subsequent
    // updates by other threads of execution may complete with minimal latency.
    impdef func Hint_SharedUpdate(priority : boolean)
    begin
        return;
    end;

</div>
