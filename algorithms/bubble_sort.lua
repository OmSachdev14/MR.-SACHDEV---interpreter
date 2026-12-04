function bubble_sort(arr, n) { 
    for (i = 1; i <= n - 1; i = i + 1) { 
        for (j = 1; j <= n - i; j = j + 1) { 
            if (arr[j] > arr[j + 1]) { 
                local temp = arr[j]; 
                arr[j] = arr[j + 1]; 
                arr[j + 1] = temp; 
            } 
        } 
    } 
} 

local arr = {}; 
arr[1] = 64; 
arr[2] = 34; 
arr[3] = 25; 
arr[4] = 12; 
arr[5] = 22; 
arr[6] = 11; 
arr[7] = 90; 

local n = 7; 
bubble_sort(arr, n);

for (local k = 1; k <= n; k = k + 1) {
    print(arr[k] + " ");
}