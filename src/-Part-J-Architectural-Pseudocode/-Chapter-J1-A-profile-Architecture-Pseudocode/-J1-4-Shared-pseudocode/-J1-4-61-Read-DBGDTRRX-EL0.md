##### ​J1.4.61 Read_DBGDTRRX_EL0

##### J1.4.61 Read_DBGDTRRX_EL0

<div>

    // Read_DBGDTRRX_EL0()
    // ===================
    // Called on reads of debug register 0x080.
    func Read_DBGDTRRX_EL0(memory_mapped : boolean) => bits(32)
    begin
        return DTRRX;
    end;

</div>
