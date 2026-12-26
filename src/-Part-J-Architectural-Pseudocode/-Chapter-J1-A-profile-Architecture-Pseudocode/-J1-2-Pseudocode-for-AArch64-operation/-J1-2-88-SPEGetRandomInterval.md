##### ​J1.2.88 SPEGetRandomInterval

##### J1.2.88 SPEGetRandomInterval

<div>

    // SPEGetRandomInterval()
    // ======================
    // Returns a random or pseudo-random byte for resetting COUNT or ECOUNT.
    impdef func SPEGetRandomInterval() => bits(8)
    begin
        return _PC[0+:8];
    end;

</div>
