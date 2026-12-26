##### ​J1.4.645 PhysicalCountInt

##### J1.4.645 PhysicalCountInt

<div>

    // PhysicalCountInt()
    // ==================
    // Returns the integral part of physical count value of the System counter.
    func PhysicalCountInt() => bits(64)
    begin
        return PhysicalCount[87:24];
    end;

</div>
