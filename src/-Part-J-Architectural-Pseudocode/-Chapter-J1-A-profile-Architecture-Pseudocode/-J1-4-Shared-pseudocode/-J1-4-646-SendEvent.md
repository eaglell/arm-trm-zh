##### ​J1.4.646 SendEvent

##### J1.4.646 SendEvent

<div>

    // SendEvent()
    // ===========
    // Signal an event to all PEs in a multiprocessor system to set their Event Registers.
    // When a PE executes the SEV instruction, it causes this function to be executed.
    impdef func SendEvent()
    begin
        SendEventLocal();
    end;

</div>
