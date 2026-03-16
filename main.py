import math
from collections import Counter

# nums=[3,2,1]
#
# b=-1
#
# for i in range(len(nums)-2,-1,-1):
#     if nums[i]<nums[i+1]:
#         b=i
#         break
#
# if b!=-1:
#     m=nums[b]
#     candidate=None
#     for i in range(b+1,len(nums)):
#         if nums[i]>m:
#             if candidate is None or nums[i]<candidate:
#                 candidate=nums[i]
#                 candidate_idx=i
#     nums[candidate_idx]=nums[b]
#     nums[b]=candidate
#     nums[b+1::]=reversed(nums[b+1::])
#
# else:
#     nums=sorted(nums)
#
#
#
# print(nums)


# nums=[10,22,12,3,0,6]
# m=float('-inf')
# leaders=[]
#
# for i in range(len(nums)-1,-1,-1):
#     if nums[i]>m:
#         m=nums[i]
#         leaders.append(nums[i])
#
# print(leaders[::-1])

# nums=[0,3,7,2,5,8,4,6,0,1]
# nums[::]=sorted(nums)
# print(nums)
# c,last,longest=0,float('-inf'),0
# for i in nums:
#     if i==last:
#         continue
#     else:
#         if i==last+1:
#             c+=1
#             last=i
#         else:
#             longest=max(longest,c)
#             last=i
#             c=1
#     longest = max(longest, c)
#
# print(longest)
#
# matrix =[[1,2,3],[4,5,6],[7,8,9]]
#
# # for i in zip(*matrix):
# #     print(i)
#
# top,left,right,bottom=0,0,len(matrix)-1,len(matrix)-1
# e=[]
#
# while top<=bottom:
#     for i in range(left,right+1):
#         e.append(matrix[top][i])
#     top+=1
#
#
#     for i in range(top,bottom+1):
#         e.append(matrix[i][right])
#     right-=1
#     print(f"TOP: {top}  Right: {right}  Left: {left}  Bottom: {bottom}")
#
#     for i in range(right,left-1,-1):
#         e.append(matrix[bottom][i])
#     bottom-=1
#     for i in range(bottom,top-1,-1):
#         e.append(matrix[i][left])
#     left+=1
#
# print(e)


# max subarry with sum k
# nums =[1,2,3,-3,1,1,1,4,2,-3]
# k=0
# s=0
# m={}
# l=-1
# for i in range(0,len(nums)):
#     s+=nums[i]
#     if s-k in m:
#         l=max(l,(i+1)-m[s-k])
#     elif s==k:
#         l=max(l,i+1)
#     if s not in m:
#         m[s]=i
# print(l)

# pascal's triangle ncr

# brute - one row
# def ncr(n,r):
#     res=1
#     for i in range(1,r+1):
#         res=res*n
#         n-=1
#         res=res/i
#     return int(res)
#
# r=6
#
# ele=[]
#
# for i in range(1,r+1):
#     ele.append(ncr(r-1,i-1))
#
# print(ele)

# optimal - one row

# r=5
# ele=[]
# res=1
#
# for i in range(0,r):
#     if i==0 or i==r-1:
#         ele.append(1)
#     else:
#         res=res*(r-i)
#         res=res/i
#         ele.append(int(res))
# print(ele)

# optimal - n rows

# numRows=7
#
# triangle=[]
#
# for r in range(1,numRows+1):
#     ele=[]
#     res=1
#     for i in range(0,r):
#         if i==0 or i==r-1:
#             ele.append(1)
#         else:
#             res=res*(r-i)
#             res=res/i
#             ele.append(int(res))
#     triangle.append(ele)
# print(triangle)

# 3 Sum - Better

# nums=[-1,0,1,2,-1,-4]
#
# ls=[]
#
# for i in range(0,len(nums)):
#     m=[]
#     for j in range(i+1,len(nums)):
#         k=-(nums[i]+nums[j])
#         if k in m:
#             ls.append(tuple(sorted([nums[i],nums[j],k])))
#         m.append(nums[j])
#
# ans=set(ls)
#
# final=[list(i) for i in ans]
#
# print(final)

# 3 Sum - Optimal

# nums=[-2,-2,-2,-1,-1,-1,0,0,0,2,2,2,2]

# nums=[-1,0,1,2,-1,-4]
# nums[::]=sorted(nums)
#
# i,j,k=0,1,len(nums)-1
#
# ls=[]
#
# while i<len(nums):
#     while j<k:
#         s=nums[i]+nums[j]+nums[k]
#         if s<0:
#             prev_j=nums[j]
#             while prev_j==nums[j]:
#                 j+=1
#         elif s==0:
#             ls.append([nums[i],nums[j],nums[k]])
#             prev_j = nums[j]
#             while prev_j == nums[j]:
#                 j+=1
#             prev_k=nums[k]
#             while prev_k==nums[k]:
#                 k-=1
#         elif s>0:
#             prev_k = nums[k]
#             while prev_k == nums[k]:
#                 k -= 1
#
#
#     prev_i=nums[i]
#     while prev_i==nums[i]:
#         i+=1
#         if i >= len(nums):
#             break
#     j=i+1
#     k=len(nums)-1
#
# print(ls)


# intervals = [[1,3],[2,6],[8,9],[9,11],[8,10],[2,4],[15,18],[16,17]]
#
# print(sorted(intervals))

# Merge Sort

# def merge_sort(arr,low,high):
#     if low>=high:
#         return
#     mid=int((low+high)/2)
#     merge_sort(arr,low,mid)
#     merge_sort(arr,mid+1,high)
#     merge(arr,low,mid,high)
#
# def merge(arr,low,mid,high):
#     i=low
#     left=arr[low:mid+1]
#     right=arr[mid+1:high+1]
#     left_idx,right_idx,l,r=low,mid+1,0,0
#     while i<=high:
#         if left[l]<=right[r]:
#             arr[i]=left[l]
#             left_idx+=1
#             l+=1
#         else:
#             arr[i]=right[r]
#             right_idx+=1
#             r+=1
#         i+=1
#         if left_idx>mid:
#             while right_idx<=high:
#                 arr[i]=right[r]
#                 right_idx+=1
#                 r+=1
#                 i+=1
#         elif right_idx>high:
#             while left_idx<=mid:
#                 arr[i]=left[l]
#                 left_idx+=1
#                 l+=1
#                 i+=1
#
#
#
# arr=[3,1,2,4,1,5,2,6,4]
# merge_sort(arr,0,8)
#
# print(arr)


# count inversions

# def merge_sort(arr,low,high,c):
#     if low>=high:
#         return
#     mid=int((low+high)/2)
#     merge_sort(arr,low,mid,c)
#     merge_sort(arr,mid+1,high,c)
#     count_inversions(arr,low,mid,high,c)
#     merge(arr,low,mid,high)
#
# def count_inversions(arr,low,mid,high,c):
#     left=arr[low:mid+1]
#     right=arr[mid+1:high+1]
#     l,r=0,0
#
#     while l<=len(left)-1 and r<=len(right)-1:
#         if left[l]>right[r]:
#             c[0]=c[0]+len(left)-l
#             r+=1
#         else:
#             l+=1
#
# def merge(arr,low,mid,high):
#     left=arr[low:mid+1]
#     right=arr[mid+1:high+1]
#     left_idx,right_idx,l,r=low,mid+1,0,0
#     i=low
#     while i<=high:
#         if left[l]<=right[r]:
#             arr[i]=left[l]
#             l+=1
#             left_idx+=1
#         else:
#             arr[i]=right[r]
#             right_idx+=1
#             r+=1
#         i+=1
#         if left_idx>mid:
#             while right_idx<=high:
#                 arr[i]=right[r]
#                 r+=1
#                 right_idx+=1
#                 i+=1
#         elif right_idx>high:
#             while left_idx<=mid:
#                 arr[i]=left[l]
#                 l+=1
#                 left_idx+=1
#                 i+=1
#
# arr=[5,3,2,4,1]
# c=[0]
# merge_sort(arr,0,4,c)
# print(arr)
# print(c[0])

# lower bound using binary search

# arr=[1,2,3,3,5,8,8,10,10,11]
#
# idx=len(arr)
#
# low,high=0,len(arr)-1
# target=9
#
# while low<=high:
#     mid=int((low+high)/2)
#     if arr[mid]>=target:
#         idx=mid
#         high=mid-1
#     else:
#         low=mid+1
#
# print(idx)

# upper bound

# arr=[1,2,3,3,5,8,8,10,10,11]
#
# idx=len(arr)
#
# low,high=0,len(arr)-1
# target=3
#
# while low<=high:
#     mid=int((low+high)/2)
#     if arr[mid]>target:
#         idx=mid
#         high=mid-1
#     else:
#         low=mid+1
#
# print(idx)

# floor and ceil

# arr=[10,20,25,25,30,40,50]
#
# target=25
#
# idx_floor,idx_ceil=0,len(arr)
# low,high=0,len(arr)-1
#
# # floor - finds the last index
# while low<=high:
#     mid = int((low + high) / 2)
#     if arr[mid]<=target:
#         idx_floor=mid
#         low=mid+1
#     else:
#         high=mid-1
#
# # ceil aka lower bound - finds the first index
# low, high = 0, len(arr) - 1
# while low<=high:
#     mid=int((low+high)/2)
#     if arr[mid]>=target:
#         idx_ceil=mid
#         high=mid-1
#     else:
#         low=mid+1
#
# print(idx_floor,idx_ceil)

# Peak element

# arr=[1,5,1,2,1]
#
# def find_peak(arr):
#
#     if len(arr)==1:
#         return 0
#
#     if arr[0]>arr[1]:
#         return 0
#     if arr[len(arr)-1]>arr[len(arr)-2]:
#         return len(arr)-1
#     low, high = 1, len(arr) - 2
#
#     while low <= high:
#         mid = int((low + high) / 2)
#         if arr[mid] > arr[mid-1]:
#             if arr[mid] > arr[mid + 1]: # peak
#                 return mid
#             else: #upward slope
#                 low=mid+1
#         elif arr[mid]<arr[mid-1] and arr[mid+1]<arr[mid]: # downward slope
#             high=mid-1
#         elif arr[mid]<arr[mid-1] and arr[mid+1]>arr[mid]: # between two slopes
#             low=mid+1
#     return -1
#
#
# print(find_peak(arr))

# Linked List

class Node:
    def __init__(self, value):
        self.value = value
        self.next=None













