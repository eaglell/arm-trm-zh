##### ​J1.2.366 SETPreSizeChoice

##### J1.2.366 SETPreSizeChoice

<div>

    // SETPreSizeChoice()
    // ==================
    // Returns the size of the set that is performed by the SETP* or SETGP* instructions
    // for this implementation, given the parameters of the destination and size of the set.
    impdef func SETPreSizeChoice(memset : SETParams) => integer
    begin
        return ARBITRARY : integer;
    end;

</div>
