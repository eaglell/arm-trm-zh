##### ​J1.4.652 SynchronizeContext

##### J1.4.652 SynchronizeContext

<div>

    // SynchronizeContext()
    // ====================
    // Context Synchronization event, includes Instruction Fetch Barrier effect
    impdef func SynchronizeContext()
    begin
        InstructionFetchBarrier();
    end;

</div>
