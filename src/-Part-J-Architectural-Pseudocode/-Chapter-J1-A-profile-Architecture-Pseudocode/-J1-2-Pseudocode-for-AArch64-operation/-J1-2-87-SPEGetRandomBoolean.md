##### ​J1.2.87 SPEGetRandomBoolean

##### J1.2.87 SPEGetRandomBoolean

<div>

    // SPEGetRandomBoolean()
    // =====================
    // Returns a random or pseudo-random boolean value.
    impdef func SPEGetRandomBoolean() => boolean
    begin
        return SPEGetRandomInterval()[0] == ‘1’;
    end;

</div>
