from heapq import heappush, heappop
from typing import List

class Twitter:

    def __init__(self):
        self.followers = {}   # userId -> set of followeeIds (who I follow)
        self.tweets = {}      # userId -> list of (counter, tweetId), oldest first
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Append-only; counter increases so recent = larger counter.
        self.tweets.setdefault(userId, []).append((self.counter, tweetId))
        self.counter += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # Feed = tweets from self + everyone I follow
        sources = set(self.followers.get(userId, set()))
        sources.add(userId)

        # Max-heap (via negated counter) seeded with the LATEST tweet per source.
        # Entry: (-counter, tweetId, authorId, index_into_author_tweets)
        heap = []
        for authorId in sources:
            tweets = self.tweets.get(authorId)
            if tweets:
                idx = len(tweets) - 1
                counter, tweetId = tweets[idx]
                heappush(heap, (-counter, tweetId, authorId, idx - 1))

        res = []
        # K-way merge: pop most recent, then advance that author's pointer.
        while heap and len(res) < 10:
            negCounter, tweetId, authorId, nextIdx = heappop(heap)
            res.append(tweetId)
            if nextIdx >= 0:
                counter, nextTweetId = self.tweets[authorId][nextIdx]
                heappush(heap, (-counter, nextTweetId, authorId, nextIdx - 1))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.followers.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followers:
            self.followers[followerId].discard(followeeId)