import heapq
class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time,tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        res = []

        users = [userId]
        users.extend(self.followMap[userId])

        for user in users:
            if self.tweets[user]:
                time, tweetId = self.tweets[user][-1]
                heapq.heappush(heap, (time, tweetId, user, -1))

        while heap and len(res) < 10:
            time, tweetId, user, index = heapq.heappop(heap)
            res.append(tweetId)
            if len(self.tweets[user]) >= abs(index-1):
                time, tweetId = self.tweets[user][index-1]
                heapq.heappush(heap, (time, tweetId, user, index-1))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
