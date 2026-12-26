##### ​J1.2.434 FirstRecordOfNode

##### J1.2.434 FirstRecordOfNode

<div>

    // FirstRecordOfNode()
    // ===================
    // Return the first record in the node that contains the record n.
    func FirstRecordOfNode(n : integer) => integer
    begin
        for q = n downto 0 do
            if IsFirstRecordOfNode(q) then return q; end;
        end;
        unreachable;
    end;

</div>
