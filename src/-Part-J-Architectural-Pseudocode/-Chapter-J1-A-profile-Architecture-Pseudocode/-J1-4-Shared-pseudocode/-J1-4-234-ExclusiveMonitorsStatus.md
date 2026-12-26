##### ​J1.4.234 ExclusiveMonitorsStatus

##### J1.4.234 ExclusiveMonitorsStatus

<div>

    // ExclusiveMonitorsStatus()
    // =========================
    // Returns ‘0’ to indicate success if the last memory write by this PE was to
    // the same physical address region endorsed by ExclusiveMonitorsPass().
    // Returns ‘1’ to indicate failure if address translation resulted in a different
    // physical address.
    impdef func ExclusiveMonitorsStatus() => bit
    begin
        return ‘0’;
    end;

</div>
