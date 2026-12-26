##### ​J1.2.115 SPESetDataVirtualAddress

##### J1.2.115 SPESetDataVirtualAddress

<div>

    // SPESetDataVirtualAddress()
    // ==========================
    // Called from SampleLoadStore() to save data virtual packet.
    // Also used by exclusive load/stores to save virtual addresses if exclusive monitor is lost
    // before a read/write is completed.
    func SPESetDataVirtualAddress(vaddress : bits(64))
    begin
        var tbi : bit;
        tbi = EffectiveTBI(vaddress, FALSE, PSTATE.EL);
        var non_tbi_is_zeros : boolean;
        non_tbi_is_zeros = ImpDefBool(“SPE non-tbi tag is zero”);
        if tbi == ‘1’ || !non_tbi_is_zeros then
            SPESampleAddress[[SPEAddrPosDataVirtual]][63:0]  = vaddress[63:0];
        else
            SPESampleAddress[[SPEAddrPosDataVirtual]][55:0]  = vaddress[55:0];
            SPESampleAddress[[SPEAddrPosDataVirtual]][63:56] = Zeros{8};
        end;
        SPESampleAddressValid[[SPEAddrPosDataVirtual]]       = TRUE;
    end;

</div>
