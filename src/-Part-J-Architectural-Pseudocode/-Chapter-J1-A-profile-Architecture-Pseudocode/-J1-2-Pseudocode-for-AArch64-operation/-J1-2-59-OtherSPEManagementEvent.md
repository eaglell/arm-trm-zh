##### ​J1.2.59 OtherSPEManagementEvent

##### J1.2.59 OtherSPEManagementEvent

<div>

    // OtherSPEManagementEvent()
    // =========================
    // Report an Other buffer management event, with the status code ‘bsc’
    func OtherSPEManagementEvent(bsc : bits(6))
    begin
        let target_el : bits(2) = DefaultSPEEvent();
        if PMBSR_EL(target_el).S == ‘0’ then
            PMBSR_EL(target_el).S   = ‘1’;       // Assert interrupt or exception
            PMBSR_EL(target_el).EC  = ‘000000’;  // Other buffer management event
            PMBSR_EL(target_el).MSS = ZeroExtend{16}(bsc);
            PMBSR_EL(target_el).MSS2 = Zeros{24};
        end;
    end;

</div>
