##### ​J1.2.365 SETPostSizeChoice

##### J1.2.365 SETPostSizeChoice

<div>

    // SETPostSizeChoice()
    // ===================
    // Returns the size of the set that is performed by the SETE* or SETGE* instructions
    // for this implementation, given the parameters of the destination and size of the set.
    impdef func SETPostSizeChoice(memset : SETParams) => integer
    begin
        return ARBITRARY : integer;
    end;

</div>
