##### ​J1.2.108 SPESampleOnSharedResource

##### J1.2.108 SPESampleOnSharedResource

<div>

    // SPESampleOnSharedResource()
    // ===========================
    // Called when the sampled instruction is executed on an SMCU or other shared resource, sets bit 25
    // of the events packet to 0b1.
    func SPESampleOnSharedResource()
    begin
        SPESampleEvents[25] = ‘1’;
    end;

</div>
