##### ​J1.4.65 Write_DBGDTRTX_EL0

##### J1.4.65 Write_DBGDTRTX_EL0

<div>

    // Write_DBGDTRTX_EL0()
    // ====================
    // Called on writes to debug register 0x08C.
    func Write_DBGDTRTX_EL0(memory_mapped : boolean, value : bits(32))
    begin
        DTRTX = value;
        return;
    end;

</div>
