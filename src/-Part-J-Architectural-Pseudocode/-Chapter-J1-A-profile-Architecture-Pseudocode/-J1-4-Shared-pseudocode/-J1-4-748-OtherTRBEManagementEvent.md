##### ​J1.4.748 OtherTRBEManagementEvent

##### J1.4.748 OtherTRBEManagementEvent

<div>

    // OtherTRBEManagementEvent()
    // ==========================
    // Report an Other buffer management event, with the status code ‘bsc’
    func OtherTRBEManagementEvent(bsc : bits(6))
    begin
        ReportTRBEManagementEvent(‘000000’, bsc);
    end;

</div>
