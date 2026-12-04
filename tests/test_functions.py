source = """ local a = 10 ;
    local b = 20 ;
    local c = a + b ;"""
source = """
    local num = 15; 
    local result = ""; 
    if (num > 20) { result = "greater"; }
    elseif (num == 15) { result = "equal";  }
    else { result = "lesser"; }
    """
source = """
    local i = 0;
    local sum = 0;

    while (i < 10) {
        i = i + 1;

        if (i == 3) {
            continue;
        }

        if (i == 7) {
            break;
        }

        sum = sum + i;
    }
    """
source = """
function make_counter() {
    local count = 0;
    function counter() {
        count = count + 1;
        return count;
    }
    return counter;
}

local c1 = make_counter();
local val1 = c1();
local val2 = c1();
"""
source = """
function factorial(n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

local result = factorial(5);
"""
source = """
local t = {};
t["name"] = "PySachdev";
t["version"] = 1;

local name = t["name"];
local ver = t["version"];
"""
source = """
local game = {};
game["player"] = {};
game["player"]["health"] = 100;

function heal(player_tbl, amount) {
    player_tbl["health"] = player_tbl["health"] + amount;
    return player_tbl["health"];
}

game["player"]["heal"] = heal;

local hp = game["player"]["heal"](game["player"], 25);
"""
source = """
local t = {};

t[1] = "apple";
t[2] = "banana";

t["count"] = 2;
t["category"] = "fruit";

local first_item = t[1];
local second_item = t[2];
local total = t["count"];
local cat = t["category"];
"""
source = """
local sum = 0;

for (local i = 1; i <= 5; i = i + 1) {
    sum = sum + i;
}
"""
source = """
local sum_with_continue = 0;
for (local i = 1; i <= 5; i = i + 1) {
    if (i == 3) {
        continue;       
    }
    sum_with_continue = sum_with_continue + i;
}

local last_val = 0;
for (local i = 1; i <= 10; i = i + 1) {
    if (i == 4) {
        break;
    }
    last_val = i;
}
"""

