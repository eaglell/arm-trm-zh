##### ​J1.2.98
SPESampleAddAddressPCVirtual

##### J1.2.98 SPESampleAddAddressPCVirtual

<div>

    // SPESampleAddAddressPCVirtual()
    // ==============================
    // Save the current PC address to sample storage.
    func SPESampleAddAddressPCVirtual()
    begin
        var ns : bit;
        var nse : bit;
        case CurrentSecurityState() of
            when SS_Secure =>
                ns = ‘0’;
                nse = ‘0’;
            when SS_NonSecure =>
                ns = ‘1’;
                nse = ‘0’;
            when SS_Realm =>
                ns = ‘1’;
                nse = ‘1’;
            otherwise =>
                unreachable;
        end;
        let el : bits(2) = PSTATE.EL;
        let pc : bits(64) = ThisInstrAddr{64}();
        SPESampleAddress[[SPEAddrPosPCVirtual]][55:0] = pc[55:0];
        SPESampleAddress[[SPEAddrPosPCVirtual]][63:56] = ns::el::nse::Zeros{4};
        SPESampleAddressValid[[SPEAddrPosPCVirtual]]   = TRUE;
    end;

</div>
