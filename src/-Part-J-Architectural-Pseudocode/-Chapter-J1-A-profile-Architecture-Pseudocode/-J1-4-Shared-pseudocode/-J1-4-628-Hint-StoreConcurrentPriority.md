##### ​J1.4.628
Hint_StoreConcurrentPriority

##### J1.4.628 Hint_StoreConcurrentPriority

<div>

    // Hint_StoreConcurrentPriority()
    // ==============================
    // Provides a hint to the memory system that if the next instruction in program order generates an
    // Explicit Memory Write Effect, then there is a performance benefit if the corresponding Explicit
    // Memory Write Effect is sequenced before Explicit Memory Effects from other threads of execution
    // in the coherence order to the same location.
    impdef func Hint_StoreConcurrentPriority()
    begin
        return;
    end;

</div>
