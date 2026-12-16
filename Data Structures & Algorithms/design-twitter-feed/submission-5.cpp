class Twitter {
    int time;
    map<int, set<int>> followees;
    map<int, vector<pair<int, int>>> posts;

public:
    Twitter() {
        time = 0;
    }

    void postTweet(int userId, int tweetId) {
        posts[userId].push_back({time,tweetId});
        time++;
    }

    vector<int> getNewsFeed(int userId) {
        priority_queue<pair<int, int>> pq;

        for (int followee : followees[userId]) {
            for (auto a : posts[followee]) {
                pq.push(a);
            }
        }
        for (auto a : posts[userId]) {
                pq.push(a);
            
            }
        vector<int> res;
    for (int i = 0; i < 10 && !pq.empty(); i++) {
            res.push_back(pq.top().second);
            pq.pop();
        }

        return res;
    }

    void follow(int followerId, int followeeId) {
        followees[followerId].insert(followeeId);
    }

    void unfollow(int followerId, int followeeId) {
        followees[followerId].erase(followeeId);
    }
};