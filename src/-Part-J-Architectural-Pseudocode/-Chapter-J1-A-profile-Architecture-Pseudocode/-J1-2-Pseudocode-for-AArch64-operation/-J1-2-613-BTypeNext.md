##### ​J1.2.613 BTypeNext

##### J1.2.613 BTypeNext

<div>

    // BTypeNext
    // =========
    // Updated every cycle with a value that depends upon the instruction being executed. Assigned to
    // PSTATE.BTYPE at the end of each cycle and then cleared to zero. Allows SPSR save/restore of
    // BTYPE for the current instruction being executed.
    var BTypeNext : bits(2);

</div>
